from app.services.keyword_matcher import build_target_keywords, match_keywords


def test_aliases_count_as_the_skill():
    resume = "Deployed services on k8s with RESTful endpoints, Postgres and a CI CD pipeline. ML models in Python."
    matches, missing = match_keywords(
        resume,
        {"high": ["Kubernetes", "REST API", "PostgreSQL", "CI/CD", "Machine Learning"], "medium": [], "low": []},
    )
    assert all(m["found"] for m in matches) and missing == []


def test_missing_keywords_are_reported_with_importance():
    matches, missing = match_keywords("I know Python.", {"high": ["Python", "Kafka"], "medium": ["Docker"], "low": []})
    assert missing == ["Kafka", "Docker"]
    assert [m["importance"] for m in matches] == ["high", "high", "medium"]


def test_case_sensitive_short_names_do_not_match_ordinary_words():
    matches, _ = match_keywords("We go over results and read widely.", {"high": ["Go", "R"], "medium": [], "low": []})
    assert not any(m["found"] for m in matches)
    matches, _ = match_keywords("Wrote services in Go and analysis in R.", {"high": ["Go", "R"], "medium": [], "low": []})
    assert all(m["found"] for m in matches)


def test_role_bank_is_used_without_a_job_description():
    _, source = build_target_keywords(None, "software-engineer")
    assert source == "role_bank"
    _, source = build_target_keywords("   ", None)
    assert source == "generic"


def test_job_description_wins_over_role_bank():
    keywords, source = build_target_keywords("Requirements\n- Experience with Snowflake and Airflow", "software-engineer")
    assert source == "job_description" and "Snowflake" in keywords["high"]


def test_word_forms_count_for_common_skills():
    matches, _ = match_keywords("Mentored four engineers and recruited two analysts.", {"high": ["Mentoring", "Recruitment"], "medium": [], "low": []})
    assert all(m["found"] for m in matches)
