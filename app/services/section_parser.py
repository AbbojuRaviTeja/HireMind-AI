import re
from typing import Dict, List

SECTION_HEADER_ALIASES: Dict[str, List[str]] = {
    "summary": ["summary", "professional summary", "objective", "profile", "about me"],
    "experience": [
        "experience", "work experience", "professional experience",
        "employment history", "work history",
    ],
    "education": ["education", "academic background", "academic history"],
    "skills": ["skills", "technical skills", "core competencies", "key skills"],
    "projects": ["projects", "personal projects", "academic projects", "key projects"],
    "open_source": [
        "open source", "open-source contributions", "certifications",
        "certificates", "licenses & certifications", "publications",
    ],
}

_HEADER_TO_SECTION = {
    alias: section for section, aliases in SECTION_HEADER_ALIASES.items() for alias in aliases
}

EMAIL_RE = re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+")
PHONE_RE = re.compile(r"(\+?\d{1,3}[\s.-]?)?(\(?\d{3,4}\)?[\s.-]?)\d{3}[\s.-]?\d{3,4}")
LINKEDIN_RE = re.compile(r"linkedin\.com/[a-zA-Z0-9\-_/]+", re.IGNORECASE)
GITHUB_RE = re.compile(r"github\.com/[a-zA-Z0-9\-_/]+", re.IGNORECASE)
URL_RE = re.compile(r"https?://[^\s,)]+", re.IGNORECASE)
YEAR_RE = re.compile(r"(19|20)\d{2}")
DEGREE_RE = re.compile(
    r"\b(bachelor|master|b\.?tech|m\.?tech|b\.?sc|m\.?sc|b\.?e\.?|m\.?e\.?|phd|ph\.?d\.?|mba|associate degree)\b",
    re.IGNORECASE,
)
BULLET_LINE_RE = re.compile(r"^\s*[•\-\*▪●]\s*|^\s*\d+[.)]\s*")


def _normalize_header(line: str) -> str | None:
    cleaned = re.sub(r"[^a-zA-Z& ]", "", line).strip().lower()
    if not cleaned or len(cleaned.split()) > 5:
        return None
    return _HEADER_TO_SECTION.get(cleaned)


def parse_sections(text: str) -> Dict[str, str]:
    lines = text.splitlines()
    sections: Dict[str, List[str]] = {name: [] for name in SECTION_HEADER_ALIASES}
    sections["header"] = []

    current = "header"
    for line in lines:
        matched_section = _normalize_header(line)
        if matched_section:
            current = matched_section
            continue
        sections[current].append(line)

    return {name: "\n".join(content).strip() for name, content in sections.items()}


def extract_contact_info(text: str) -> Dict[str, bool]:
    head = text[:1500]
    return {
        "email": bool(EMAIL_RE.search(head)),
        "phone": bool(PHONE_RE.search(head)),
        "linkedin": bool(LINKEDIN_RE.search(head)),
        "portfolio_or_github": bool(GITHUB_RE.search(text) or URL_RE.search(head)),
    }


def has_degree_info(education_text: str) -> bool:
    return bool(DEGREE_RE.search(education_text)) and bool(YEAR_RE.search(education_text))


def bullet_lines(section_text: str) -> List[str]:
    lines = [l.strip() for l in section_text.splitlines() if l.strip()]
    bullets = [BULLET_LINE_RE.sub("", l).strip() for l in lines if len(l.strip()) > 15]
    return bullets or lines


def quantification_ratio(lines: List[str]) -> float:
    if not lines:
        return 0.0
    quantified = sum(1 for l in lines if re.search(r"\d", l))
    return quantified / len(lines)


def action_verb_ratio(lines: List[str], action_verbs: List[str]) -> float:
    if not lines:
        return 0.0
    verbs = {v.lower() for v in action_verbs}
    matched = 0
    for line in lines:
        first_word = re.sub(r"[^a-zA-Z]", "", line.split(" ")[0]).lower()
        if first_word in verbs:
            matched += 1
    return matched / len(lines)


def has_link(section_text: str) -> bool:
    return bool(GITHUB_RE.search(section_text) or URL_RE.search(section_text))


def count_skills(skills_text: str) -> int:
    if not skills_text.strip():
        return 0
    parts = [p.strip() for chunk in skills_text.split("\n") for p in chunk.replace("|", ",").split(",")]
    return len([p for p in parts if p and len(p) < 40])
