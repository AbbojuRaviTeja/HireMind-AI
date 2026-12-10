from typing import Dict, List, Optional, Tuple

from app.data.keyword_bank import GENERIC_KEYWORD_BANK, ROLE_KEYWORD_BANK
from app.services.jd_parser import extract_jd_keywords
from app.services.skill_matching import skill_in_text


def _keywords_from_role(target_role: Optional[str]) -> Dict[str, List[str]]:
    return ROLE_KEYWORD_BANK.get(target_role or "", GENERIC_KEYWORD_BANK)


def build_target_keywords(
    job_description: Optional[str], target_role: Optional[str]
) -> Tuple[Dict[str, List[str]], str]:
    if job_description and job_description.strip():
        keywords = extract_jd_keywords(job_description)
        if keywords["high"] or keywords["medium"] or keywords["low"]:
            return keywords, "job_description"
    return _keywords_from_role(target_role), "role_bank" if target_role else "generic"


def match_keywords(resume_text: str, target_keywords: Dict[str, List[str]]):
    matches = []
    for importance in ("high", "medium", "low"):
        for keyword in target_keywords.get(importance, []):
            matches.append(
                {"keyword": keyword, "found": skill_in_text(resume_text, keyword), "importance": importance}
            )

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
