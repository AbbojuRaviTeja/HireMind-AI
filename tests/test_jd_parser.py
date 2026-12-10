from app.services.jd_parser import extract_jd_keywords, split_requirements

JD = """About us
We are a fast-growing company with great benefits and a 401k plan. EEO employer.

Responsibilities
- Design and build backend services used by millions of customers
- Review code and mentor junior engineers

Requirements
- 3+ years of experience with Python and PostgreSQL
- Strong knowledge of Kubernetes and Docker
- Experience building REST APIs

Nice to have
- Experience with Kafka
- Familiarity with Terraform

Benefits
- Free lunch, PTO, gym
"""


def test_required_section_is_high_and_nice_to_have_is_low():
    kw = extract_jd_keywords(JD)
    assert {"Python", "PostgreSQL", "Kubernetes", "Docker", "REST API"} <= set(kw["high"])
    assert {"Kafka", "Terraform"} <= set(kw["low"])


def test_company_boilerplate_never_becomes_a_keyword():
    kw = extract_jd_keywords(JD)
    everything = kw["high"] + kw["medium"] + kw["low"]
    assert "EEO" not in everything and "PTO" not in everything and "401k" not in everything


def test_skills_outside_the_old_five_role_banks_are_found():
    kw = extract_jd_keywords("Requirements\n- Experience with Rust, Snowflake and Terraform in production")
    assert {"Rust", "Snowflake", "Terraform"} <= set(kw["high"])


def test_go_only_counts_next_to_other_skills():
    assert "Go" not in sum(extract_jd_keywords("Requirements\n- Go to market experience is useful").values(), [])
    assert "Go" in sum(extract_jd_keywords("Requirements\n- Proficiency in Python, Go and Java").values(), [])


def test_split_requirements_orders_by_importance_and_skips_boilerplate():
    reqs = split_requirements(JD)
    texts = [r["text"] for r in reqs]
    assert not any("401k" in t or "Free lunch" in t for t in texts)
    importances = [r["importance"] for r in reqs]
    assert importances == sorted(importances, key={"high": 0, "medium": 1, "low": 2}.get)
    assert any(r["importance"] == "high" and "Kubernetes" in r["text"] for r in reqs)
    assert any(r["importance"] == "low" and "Kafka" in r["text"] for r in reqs)


def test_inline_cues_override_the_section():
    reqs = split_requirements("Requirements\n- Experience with Spark is preferred for this role")
    assert reqs[0]["importance"] == "low"


def test_requirements_are_capped():
    jd = "Requirements\n" + "\n".join(f"- Experience number {i} with distinct tooling area" for i in range(80))
    assert len(split_requirements(jd)) == 30
