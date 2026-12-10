"""Semantic comparison of a resume against the requirements in a job description.

Each requirement line from the job description is embedded and compared with the resume's own
lines. A requirement counts as covered when the best resume line is close enough in meaning, or
when every skill the requirement names is literally in the resume. The embedder is passed in so
this module is testable without OpenAI.
"""

import math
import re
from typing import Callable, Dict, List, Optional

from app.services.jd_parser import split_requirements, skills_in_text
from app.services.skill_matching import skill_in_text

# Cosine similarity for text-embedding-3-small. These are starting values, not measured ones:
# related sentences usually land around 0.4-0.6 and unrelated ones below 0.25. Re-tune them
# against a few real resumes when the API is reachable (see tests/test_jd_matcher.py).
COVERED_THRESHOLD = 0.42
PARTIAL_THRESHOLD = 0.30

MAX_RESUME_CHUNKS = 60
MIN_CHUNK_CHARS = 25
_WEIGHT = {"high": 3, "medium": 2, "low": 1}
_BULLET_RE = re.compile(r"^\s*(?:[-*•▪◦●·–—]|\d{1,2}[.)])\s+")

Embedder = Callable[[List[str]], List[List[float]]]


def chunk_resume(resume_text: str) -> List[str]:
    """Resume lines long enough to carry meaning, longest-first when over the cap."""
    chunks: List[str] = []
    seen = set()
    for raw in resume_text.splitlines():
        line = _BULLET_RE.sub("", raw).strip()
        if len(line) < MIN_CHUNK_CHARS or line.lower() in seen:
            continue
        seen.add(line.lower())
        chunks.append(line[:400])
    if len(chunks) > MAX_RESUME_CHUNKS:
        keep = set(sorted(range(len(chunks)), key=lambda i: -len(chunks[i]))[:MAX_RESUME_CHUNKS])
        chunks = [c for i, c in enumerate(chunks) if i in keep]
    return chunks


def _cosine(a: List[float], b: List[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb) if na and nb else 0.0


def _status(similarity: float, named_skills: List[str], resume_text: str) -> str:
    if named_skills and all(skill_in_text(resume_text, s) for s in named_skills):
        return "covered"
    if similarity >= COVERED_THRESHOLD:
        return "covered"
    if similarity >= PARTIAL_THRESHOLD:
        return "partial"
    return "missing"


def match_requirements(
    resume_text: str, job_description: str, embed: Embedder
) -> Optional[Dict]:
    """Coverage report, or None when the job description has nothing to compare."""
    requirements = split_requirements(job_description)
    chunks = chunk_resume(resume_text)
    if not requirements or not chunks:
        return None

    vectors = embed([r["text"] for r in requirements] + chunks)
    req_vectors, chunk_vectors = vectors[: len(requirements)], vectors[len(requirements):]

    rows = []
    earned = possible = 0.0
    for req, req_vec in zip(requirements, req_vectors):
        sims = [_cosine(req_vec, cv) for cv in chunk_vectors]
        best_idx = max(range(len(sims)), key=sims.__getitem__)
        similarity = sims[best_idx]
        status = _status(similarity, skills_in_text(req["text"]), resume_text)
        weight = _WEIGHT[req["importance"]]
        possible += weight
        earned += weight * {"covered": 1.0, "partial": 0.5, "missing": 0.0}[status]
        rows.append(
            {
                "text": req["text"],
                "importance": req["importance"],
                "status": status,
                "similarity": round(similarity, 2),
                "evidence": chunks[best_idx] if status != "missing" else None,
            }
        )

    return {
        "matchScore": round(100 * earned / possible) if possible else 0,
        "requirements": rows,
        "missingRequirements": [r["text"] for r in rows if r["status"] == "missing"],
    }
