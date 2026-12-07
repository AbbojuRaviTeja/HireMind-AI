import re
from typing import Dict, List, Optional, Tuple

from app.data.keyword_bank import GENERIC_KEYWORD_BANK, MASTER_SKILLS, ROLE_KEYWORD_BANK

ACRONYM_RE = re.compile(r"\b[A-Z]{2,6}\b")
_ACRONYM_STOPWORDS = {"I", "A", "THE", "AND", "OR", "FOR", "WITH", "OF", "TO", "IN"}


def _word_boundary_pattern(keyword: str) -> re.Pattern:
    escaped = re.escape(keyword)
    return re.compile(rf"(?<![a-zA-Z0-9]){escaped}(?![a-zA-Z0-9])", re.IGNORECASE)


def _keywords_from_role(target_role: Optional[str]) -> Dict[str, List[str]]:
    return ROLE_KEYWORD_BANK.get(target_role or "", GENERIC_KEYWORD_BANK)


def _keywords_from_job_description(job_description: str) -> Dict[str, List[str]]:
    jd_lower = job_description.lower()
    high: List[str] = []
    medium: List[str] = []

    for skill in MASTER_SKILLS:
        pattern = _word_boundary_pattern(skill)
        occurrences = len(pattern.findall(job_description))
        if occurrences == 0:
            continue
        (high if occurrences > 1 else medium).append(skill)

    found_acronyms = {
        a for a in ACRONYM_RE.findall(job_description) if a not in _ACRONYM_STOPWORDS
    }
    for acronym in found_acronyms:
        if acronym.lower() not in jd_lower:
            continue
        if not any(acronym.lower() == k.lower() for k in high + medium):
            medium.append(acronym)

    return {"high": high, "medium": medium, "low": []}


def build_target_keywords(
    job_description: Optional[str], target_role: Optional[str]
) -> Tuple[Dict[str, List[str]], str]:
    if job_description and job_description.strip():
        keywords = _keywords_from_job_description(job_description)
        if keywords["high"] or keywords["medium"]:
            return keywords, "job_description"
    return _keywords_from_role(target_role), "role_bank" if target_role else "generic"


def match_keywords(resume_text: str, target_keywords: Dict[str, List[str]]):
    matches = []
    for importance in ("high", "medium", "low"):
        for keyword in target_keywords.get(importance, []):
            found = bool(_word_boundary_pattern(keyword).search(resume_text))
            matches.append({"keyword": keyword, "found": found, "importance": importance})

    # de-duplicate keeping first occurrence (case-insensitive)
    seen = set()
    deduped = []
    for m in matches:
        key = m["keyword"].lower()
        if key in seen:
            continue
        seen.add(key)
        deduped.append(m)

    missing = [m["keyword"] for m in deduped if not m["found"]]
    return deduped, missing
