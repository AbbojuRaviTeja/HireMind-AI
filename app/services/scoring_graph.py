from typing import Optional, TypedDict

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langgraph.graph import END, START, StateGraph
from pydantic import BaseModel, Field

from app import config
from app.services.embeddings import embed_text
from app.services.rag_scorer import RagServiceError, build_deterministic_signals, build_user_prompt, build_retrieval_query
from app.services.score_guard import SECTION_NAMES, route_after_score, validation_error
from app.services.vector_store import query_similar


RETRIEVE_GENERAL = 6
RETRIEVE_ROLE = 2


class SectionScore(BaseModel):
    name: str
    score: int = Field(ge=0, le=100)
    feedback: str


class ResumeScore(BaseModel):
    overallScore: int = Field(ge=0, le=100)
    atsScore: int = Field(ge=0, le=100)
    sections: list[SectionScore]
    suggestions: list[str] = Field(min_length=4, max_length=8)


class ScoreState(TypedDict, total=False):
    resume_text: str
    sections: dict
    contact_info: dict
    target_role: Optional[str]
    job_description: Optional[str]
    keyword_matches: list
    missing_keywords: list
    jd_match: Optional[dict]
    retrieved: list
    signals: dict
    analysis: Optional[dict]
    attempt: int
    validation_error: str


_SYSTEM_PROMPT = f"""You are an expert ATS (Applicant Tracking System) resume reviewer.
Score the candidate's resume using the retrieved best-practice guidance and the
precomputed structural signals provided to you — do not invent facts about the
resume that aren't present in the given text.

Score exactly these {len(SECTION_NAMES)} sections, in this order, using these exact names: {", ".join(SECTION_NAMES)}.

- overallScore: weighted overall quality of the resume as a candidate document (0-100).
- atsScore: how reliably an ATS would parse and keyword-match this resume (0-100),
  weighing formatting/parseability and keyword coverage more heavily than prose quality.
- Each section score (0-100) should reflect that section's actual completeness and
  quality based on the resume text and the provided signals for that section.
- When a job description match is provided, treat its requirement statuses as ground truth.
  Never say the resume covers a requirement listed as NOT evidenced or weakly evidenced, and
  make the suggestions address the most important of those gaps (high importance first) with
  specific, honest advice: what real experience to surface, or what to learn if it is missing.
- suggestions: 4-8 concrete, specific, actionable suggestions the candidate can act on,
  grounded in the retrieved best-practice guidance and tailored to this resume's actual
  weaknesses (reference specific missing keywords by name when relevant — they are
  provided to you). Do not give generic advice that doesn't apply to this resume.
"""

_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", _SYSTEM_PROMPT),
        ("human", "{user_prompt}"),
    ]
)


def retrieve_node(state: ScoreState) -> dict:
    try:
        query = build_retrieval_query(state["resume_text"], state.get("target_role"), state.get("job_description"))
        vector = embed_text(query)
        retrieved = query_similar(vector, top_k=RETRIEVE_GENERAL)
        if state.get("target_role"):
            # Guarantee role-specific guidance even when general advice scores higher.
            seen = {c["text"] for c in retrieved}
            retrieved += [
                c
                for c in query_similar(vector, top_k=RETRIEVE_ROLE, category=f"role_{state['target_role']}")
                if c["text"] not in seen
            ]
    except Exception as exc:  # noqa: BLE001
        raise RagServiceError("Knowledge base retrieval failed. Please try again shortly.") from exc
    return {"retrieved": retrieved}


def signals_node(state: ScoreState) -> dict:
    return {"signals": build_deterministic_signals(state["sections"], state["contact_info"])}


def score_node(state: ScoreState) -> dict:
    attempt = state.get("attempt", 0) + 1
    user_prompt = build_user_prompt(
        resume_text=state["resume_text"],
        retrieved=state.get("retrieved") or [],
        signals=state.get("signals") or {},
        keyword_matches=state.get("keyword_matches") or [],
        missing_keywords=state.get("missing_keywords") or [],
        target_role=state.get("target_role"),
        job_description=state.get("job_description"),
        validation_error=state.get("validation_error") or "",
        jd_match=state.get("jd_match"),
    )
    model = ChatOpenAI(model=config.CHAT_MODEL, temperature=0.2, api_key=config.OPENAI_API_KEY)
    try:
        result = (_prompt | model.with_structured_output(ResumeScore)).invoke({"user_prompt": user_prompt})
        analysis = result.model_dump()
        error = validation_error(analysis)
    except Exception as exc:  # noqa: BLE001
        analysis = None
        error = str(exc)
    return {"analysis": analysis, "attempt": attempt, "validation_error": error}


def build_scoring_graph():
    graph = StateGraph(ScoreState)
    graph.add_node("retrieve", retrieve_node)
    graph.add_node("signals", signals_node)
    graph.add_node("score", score_node)
    graph.add_edge(START, "retrieve")
    graph.add_edge(START, "signals")
    graph.add_edge("retrieve", "score")
    graph.add_edge("signals", "score")
    graph.add_conditional_edges("score", route_after_score, {"score": "score", "end": END})
    return graph.compile()


_graph = None


def run_scoring_graph(
    resume_text: str,
    sections: dict,
    contact_info: dict,
    target_role: Optional[str],
    job_description: Optional[str],
    keyword_matches: list,
    missing_keywords: list,
    jd_match: Optional[dict] = None,
) -> dict:
    global _graph
    if _graph is None:
        _graph = build_scoring_graph()

    try:
        result = _graph.invoke(
            {
                "resume_text": resume_text,
                "sections": sections,
                "contact_info": contact_info,
                "target_role": target_role,
                "job_description": job_description,
                "keyword_matches": keyword_matches,
                "missing_keywords": missing_keywords,
                "jd_match": jd_match,
                "attempt": 0,
                "validation_error": "",
            }
        )
    except RagServiceError:
        raise
    except Exception as exc:  # noqa: BLE001
        raise RagServiceError("AI analysis is temporarily unavailable. Please try again shortly.") from exc

    if result.get("validation_error") or validation_error(result.get("analysis")):
        raise RagServiceError("AI analysis returned an unexpected response. Please try again.")
    return result["analysis"]
