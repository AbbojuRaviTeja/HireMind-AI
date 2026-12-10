import math
import re

from app.services.jd_matcher import chunk_resume, match_requirements

DIM = 256


def fake_embed(texts):
    """Bag-of-words hashing vectors: texts sharing words are close. Stands in for OpenAI."""
    vectors = []
    for text in texts:
        v = [0.0] * DIM
        for token in re.findall(r"[a-z0-9+#.]+", text.lower()):
            v[hash(token) % DIM] += 1.0
        norm = math.sqrt(sum(x * x for x in v)) or 1.0
        vectors.append([x / norm for x in v])
    return vectors


RESUME = """Jane Doe
Experience
- Built and operated payment microservices with Python and PostgreSQL serving 2M users
- Led migration of the deployment pipeline to Kubernetes on AWS with zero downtime
- Mentored four junior engineers and ran weekly code reviews
Skills
Python, PostgreSQL, Kubernetes, AWS
"""

JD = """Requirements
- Experience building backend services with Python and PostgreSQL
- Hands-on experience running workloads on Kubernetes
- Expertise in COBOL mainframe batch processing for insurance claims

Nice to have
- Experience mentoring junior engineers through code reviews
"""


def test_chunks_skip_short_lines_and_bullets():
    chunks = chunk_resume(RESUME)
    assert all(len(c) >= 25 for c in chunks)
    assert not any(c.startswith("-") for c in chunks)
    assert "Jane Doe" not in chunks


def test_covered_and_missing_requirements():
    result = match_requirements(RESUME, JD, fake_embed)
    by_text = {r["text"]: r for r in result["requirements"]}
    python_req = by_text["Experience building backend services with Python and PostgreSQL"]
    cobol_req = by_text["Expertise in COBOL mainframe batch processing for insurance claims"]
    assert python_req["status"] == "covered" and python_req["evidence"]
    assert cobol_req["status"] == "missing" and cobol_req["evidence"] is None
    assert result["missingRequirements"] == [cobol_req["text"]]


def test_score_weights_importance():
    result = match_requirements(RESUME, JD, fake_embed)
    # high: Python covered, Kubernetes covered, COBOL missing; low: mentoring covered -> (3+3+0+1)/(9+1)
    assert result["matchScore"] == 70


def test_missing_high_requirements_listed_before_lower_ones():
    jd = "Requirements\n- Deep knowledge of Fortran numerical simulation kernels\n\nNice to have\n- Knowledge of Haskell type systems"
    result = match_requirements(RESUME, jd, fake_embed)
    assert result["missingRequirements"][0].startswith("Deep knowledge of Fortran")


def test_nothing_to_compare_returns_none():
    assert match_requirements(RESUME, "Join us!", fake_embed) is None
    assert match_requirements("short", JD, fake_embed) is None
