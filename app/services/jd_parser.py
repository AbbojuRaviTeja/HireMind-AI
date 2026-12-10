"""Turns a pasted job description into weighted requirements and skill keywords.

Pure functions, no network. A line's weight comes from where it sits ("Requirements" is high,
"Nice to have" is low, "Responsibilities" is medium) and from cue words inside the line
("must have", "preferred", "5+ years"). Company boilerplate (about us, benefits, equal
opportunity) is dropped so "401k" or "EEO" never become required skills.
"""

import re
from typing import Dict, List, Optional, TypedDict

from app.data.keyword_bank import AMBIGUOUS_JD_SKILLS, MASTER_SKILLS
from app.services.skill_matching import count_skill, skill_in_text

MAX_REQUIREMENTS = 30
MIN_REQUIREMENT_WORDS = 3

_BULLET_RE = re.compile(r"^\s*(?:[-*•▪◦●·–—]|\d{1,2}[.)])\s+")
_MARKUP_RE = re.compile(r"[#*_`]+")

_REQUIRED_HEADINGS = {
    "requirements", "required", "required skills", "required qualifications", "qualifications",
    "minimum qualifications", "basic qualifications", "must have", "must haves", "must-have",
    "must-haves", "what you'll need", "what you will need", "what you bring", "what we're looking for",
    "what we are looking for", "who you are", "you have", "you should have", "about you", "your profile",
    "skills", "technical skills", "key skills", "skills and experience", "skills & experience",
    "experience", "requirements and qualifications", "requirements & qualifications",
}
_PREFERRED_HEADINGS = {
    "preferred", "preferred qualifications", "preferred skills", "nice to have", "nice-to-have",
    "nice to haves", "nice-to-haves", "bonus", "bonus points", "good to have", "desired",
    "desired skills", "additional qualifications", "pluses", "a plus", "it's a plus", "extra credit",
}
_RESPONSIBILITY_HEADINGS = {
    "responsibilities", "key responsibilities", "your responsibilities", "what you'll do",
    "what you will do", "the role", "role", "duties", "your impact", "day to day", "in this role",
    "about the role", "job description", "what you'll be doing", "role overview",
}
_SKIP_HEADINGS = {
    "about us", "about the company", "who we are", "company overview", "benefits", "perks",
    "perks and benefits", "what we offer", "compensation", "salary", "why join us", "why us",
    "our values", "how to apply", "equal opportunity", "equal opportunity employer", "diversity",
    "diversity and inclusion", "location", "our culture", "our mission",
}

_PREFERRED_CUE = re.compile(r"\b(nice to have|nice-to-have|preferred|a plus|bonus|good to have|ideally|desirable)\b", re.I)
_REQUIRED_CUE = re.compile(r"\b(must[- ]have|must|required|requires|minimum|essential|mandatory)\b|\b\d{1,2}\+?\s*(?:years|yrs)\b", re.I)

_ACRONYM_RE = re.compile(r"\b[A-Z]{2,6}\b")
_ACRONYM_STOPWORDS = {
    "I", "A", "THE", "AND", "OR", "FOR", "WITH", "OF", "TO", "IN", "EEO", "USA", "US", "UK", "PTO",
    "ASAP", "CEO", "CTO", "CFO", "COO", "FAQ", "LLC", "INC", "ETC", "HR", "IT", "AM", "PM", "EOE",
    "FTE", "ROI", "MBA", "BS", "MS", "BA", "BE", "BTECH", "PHD", "ALL", "NOT", "YOU", "OUR", "WE",
}
_RANK = {"high": 3, "medium": 2, "low": 1}


class Requirement(TypedDict):
    text: str
    importance: str  # "high" | "medium" | "low"


def _clean(line: str) -> str:
    return _MARKUP_RE.sub("", _BULLET_RE.sub("", line)).strip()


def _heading_kind(line: str) -> Optional[str]:
    """Return the section a heading opens, or None when the line is not a heading."""
    if _BULLET_RE.match(line):
        return None
    norm = _clean(line).lower().rstrip(":").strip()
    norm = re.sub(r"\s*\([^)]*\)$", "", norm)
    if not norm or len(norm.split()) > 6:
        return None
    for kind, names in (
        ("required", _REQUIRED_HEADINGS),
        ("preferred", _PREFERRED_HEADINGS),
        ("responsibilities", _RESPONSIBILITY_HEADINGS),
        ("skip", _SKIP_HEADINGS),
    ):
        if norm in names:
            return kind
    return None


def _line_importance(text: str, section: Optional[str]) -> str:
    if _PREFERRED_CUE.search(text):
        return "low"
    if _REQUIRED_CUE.search(text):
        return "high"
    return {"required": "high", "preferred": "low"}.get(section or "", "medium")


def _split_long(text: str) -> List[str]:
    if len(text) <= 250:
        return [text]
    return [p.strip() for p in re.split(r"(?<=[.;])\s+", text) if p.strip()]


def _scan(job_description: str) -> List[Requirement]:
    """Every non-boilerplate line with its importance, in document order."""
    out: List[Requirement] = []
    section: Optional[str] = None
    for raw in job_description.splitlines():
        if not raw.strip():
            continue
        kind = _heading_kind(raw)
        if kind is not None:
            section = kind
            continue
        if section == "skip":
            continue
        for piece in _split_long(_clean(raw)):
            if piece:
                out.append({"text": piece, "importance": _line_importance(piece, section)})
    return out


def split_requirements(job_description: str) -> List[Requirement]:
    """Sentences worth comparing with the resume, most important first (capped)."""
    seen = set()
    picked: List[Requirement] = []
    for item in _scan(job_description):
        text = item["text"]
        if len(text.split()) < MIN_REQUIREMENT_WORDS or text.lower() in seen:
            continue
        seen.add(text.lower())
        picked.append(item)
    picked.sort(key=lambda r: -_RANK[r["importance"]])  # stable: keeps document order inside a level
    return picked[:MAX_REQUIREMENTS]


def skills_in_text(text: str) -> List[str]:
    """Recognised skills mentioned in one piece of text, in vocabulary order."""
    found = [s for s in MASTER_SKILLS if s not in AMBIGUOUS_JD_SKILLS and skill_in_text(text, s)]
    if found:
        found += [s for s in MASTER_SKILLS if s in AMBIGUOUS_JD_SKILLS and skill_in_text(text, s)]
    return found


def extract_jd_keywords(job_description: str) -> Dict[str, List[str]]:
    """Skills and acronyms the job description asks for, bucketed by importance."""
    lines = _scan(job_description)
    body = "\n".join(item["text"] for item in lines)

    best: Dict[str, str] = {}
    order: List[str] = []

    def note(keyword: str, importance: str) -> None:
        if keyword not in best:
            order.append(keyword)
            best[keyword] = importance
        elif _RANK[importance] > _RANK[best[keyword]]:
            best[keyword] = importance

    known_lower = set()
    for item in lines:
        for skill in skills_in_text(item["text"]):
            note(skill, item["importance"])
            known_lower.add(skill.lower())

    for item in lines:
        for acronym in _ACRONYM_RE.findall(item["text"]):
            if acronym in _ACRONYM_STOPWORDS or acronym.lower() in known_lower:
                continue
            note(acronym, item["importance"])
            known_lower.add(acronym.lower())

    result: Dict[str, List[str]] = {"high": [], "medium": [], "low": []}
    for keyword in order:
        importance = best[keyword]
        if importance == "medium" and count_skill(body, keyword) >= 3:
            importance = "high"  # repeated three times is a theme of the posting
        result[importance].append(keyword)
    return result
