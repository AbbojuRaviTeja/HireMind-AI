from typing import Literal

SECTION_NAMES = [
    "Contact Info",
    "Summary",
    "Work Experience",
    "Education",
    "Skills",
    "Projects",
    "Open Source & Certifications",
]

MAX_SCORE_ATTEMPTS = 2


def validation_error(analysis: dict | None) -> str:
    if not analysis:
        return "The model returned no score."

    for field in ("overallScore", "atsScore"):
        score = analysis.get(field)
        if not isinstance(score, int) or isinstance(score, bool) or not 0 <= score <= 100:
            return f"{field} must be an integer from 0 to 100."

    sections = analysis.get("sections")
    if not isinstance(sections, list) or len(sections) != len(SECTION_NAMES):
        return f"Score exactly these {len(SECTION_NAMES)} sections: {', '.join(SECTION_NAMES)}."

    names = [section.get("name") for section in sections if isinstance(section, dict)]
    if names != SECTION_NAMES:
        return f"Section names must be exactly: {', '.join(SECTION_NAMES)}."

    suggestions = analysis.get("suggestions")
    if not isinstance(suggestions, list) or not 4 <= len(suggestions) <= 8:
        return "Return 4 to 8 suggestions."

    return ""


def route_after_score(state: dict) -> Literal["score", "end"]:
    if not state.get("validation_error"):
        return "end"
    if state.get("attempt", 0) >= MAX_SCORE_ATTEMPTS:
        return "end"
    return "score"
