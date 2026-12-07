import json
from typing import Dict, List, Optional

from app.data.keyword_bank import ACTION_VERBS
from app.services.section_parser import (
    action_verb_ratio,
    bullet_lines,
    count_skills,
    has_degree_info,
    has_link,
    quantification_ratio,
)


class RagServiceError(Exception):
    pass


def build_deterministic_signals(sections: Dict[str, str], contact_info: Dict[str, bool]) -> Dict:
    experience_bullets = bullet_lines(sections.get("experience", ""))
    return {
        "contact_info_present": contact_info,
        "summary_word_count": len(sections.get("summary", "").split()),
        "experience_quantification_ratio": round(quantification_ratio(experience_bullets), 2),
        "experience_action_verb_ratio": round(action_verb_ratio(experience_bullets, ACTION_VERBS), 2),
        "education_has_degree_and_year": has_degree_info(sections.get("education", "")),
        "skills_listed_count": count_skills(sections.get("skills", "")),
        "projects_section_present": bool(sections.get("projects", "").strip()),
        "projects_has_link": has_link(sections.get("projects", "")),
        "open_source_or_certifications_present": bool(sections.get("open_source", "").strip()),
    }


def build_retrieval_query(resume_text: str, target_role: Optional[str], job_description: Optional[str]) -> str:
    parts = ["Resume ATS scoring and improvement best practices."]
    if target_role:
        parts.append(f"Target role: {target_role}.")
    if job_description:
        parts.append(f"Job description: {job_description[:1500]}")
    parts.append(f"Resume excerpt:\n{resume_text[:2000]}")
    return "\n".join(parts)


def build_user_prompt(
    resume_text: str,
    retrieved: List[dict],
    signals: Dict,
    keyword_matches: List[dict],
    missing_keywords: List[str],
    target_role: Optional[str],
    job_description: Optional[str],
    validation_error: str = "",
) -> str:
    context_block = "\n\n".join(f"- ({c['category']}) {c['text']}" for c in retrieved) or "(none retrieved)"
    found_keywords = [k["keyword"] for k in keyword_matches if k["found"]]
    correction = f"\n\nPREVIOUS OUTPUT WAS REJECTED: {validation_error}\nFix it and try again." if validation_error else ""
    return f"""RETRIEVED BEST-PRACTICE GUIDANCE:
{context_block}

PRECOMPUTED STRUCTURAL SIGNALS (ground truth, do not contradict these):
{json.dumps(signals, indent=2)}

KEYWORD MATCH RESULTS (ground truth — found in resume vs missing):
Found: {", ".join(found_keywords) or "(none)"}
Missing: {", ".join(missing_keywords) or "(none)"}

TARGET ROLE: {target_role or "(not specified)"}
JOB DESCRIPTION: {job_description[:2000] if job_description else "(not provided)"}

RESUME TEXT:
{resume_text}{correction}
"""


def generate_rag_analysis(
    resume_text: str,
    sections: Dict[str, str],
    contact_info: Dict[str, bool],
    target_role: Optional[str],
    job_description: Optional[str],
    keyword_matches: List[dict],
    missing_keywords: List[str],
) -> dict:
    from app.services.scoring_graph import run_scoring_graph

    return run_scoring_graph(
        resume_text=resume_text,
        sections=sections,
        contact_info=contact_info,
        target_role=target_role,
        job_description=job_description,
        keyword_matches=keyword_matches,
        missing_keywords=missing_keywords,
    )
