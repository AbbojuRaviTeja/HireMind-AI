from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from app.services.score_guard import SECTION_NAMES, route_after_score, validation_error


def _valid_analysis() -> dict:
    return {
        "overallScore": 80,
        "atsScore": 70,
        "sections": [{"name": name, "score": 60, "feedback": "ok"} for name in SECTION_NAMES],
        "suggestions": ["Add metrics.", "Name the stack.", "Show ownership.", "Cut filler."],
    }


def test_valid_analysis_has_no_error():
    assert validation_error(_valid_analysis()) == ""


def test_rejects_wrong_section_count_and_suggestion_count():
    analysis = _valid_analysis()
    analysis["sections"] = analysis["sections"][:6]
    assert "7" in validation_error(analysis)

    analysis = _valid_analysis()
    analysis["suggestions"] = ["only one"]
    assert "4 to 8" in validation_error(analysis)


def test_graph_retries_a_bad_score_once_then_stops():
    class State(TypedDict, total=False):
        analysis: dict | None
        attempt: int
        validation_error: str

    def bad_score(state: State) -> dict:
        return {
            "analysis": {"suggestions": []},
            "attempt": state.get("attempt", 0) + 1,
            "validation_error": "Return 4 to 8 suggestions.",
        }

    graph = StateGraph(State)
    graph.add_node("score", bad_score)
    graph.add_edge(START, "score")
    graph.add_conditional_edges("score", route_after_score, {"score": "score", "end": END})

    result = graph.compile().invoke({"attempt": 0, "validation_error": ""})
    assert result["attempt"] == 2


def test_graph_stops_when_the_score_is_valid():
    class State(TypedDict, total=False):
        analysis: dict | None
        attempt: int
        validation_error: str

    def good_score(state: State) -> dict:
        return {"analysis": _valid_analysis(), "attempt": state.get("attempt", 0) + 1, "validation_error": ""}

    graph = StateGraph(State)
    graph.add_node("score", good_score)
    graph.add_edge(START, "score")
    graph.add_conditional_edges("score", route_after_score, {"score": "score", "end": END})

    result = graph.compile().invoke({"attempt": 0, "validation_error": ""})
    assert result["attempt"] == 1
    assert route_after_score(result) == "end"
