from app.data.kb_documents import KB_DOCUMENTS


def test_ids_are_unique_and_fields_present():
    ids = [d["id"] for d in KB_DOCUMENTS]
    assert len(ids) == len(set(ids))
    for d in KB_DOCUMENTS:
        assert set(d) == {"id", "category", "text"}
        assert d["id"] and d["category"] and d["text"].strip()


def test_documents_are_chunk_sized():
    for d in KB_DOCUMENTS:
        words = len(d["text"].split())
        assert 30 <= words <= 140, f"{d['id']} has {words} words"


def test_every_selectable_role_has_at_least_two_documents():
    for role in ("software-engineer", "product-manager", "data-scientist", "designer", "marketing"):
        assert sum(d["category"] == f"role_{role}" for d in KB_DOCUMENTS) >= 2, role


def test_job_description_industry_and_stage_guidance_exist():
    categories = {d["category"] for d in KB_DOCUMENTS}
    assert "job_description_tailoring" in categories and "career_stage" in categories
    assert sum(c.startswith("industry_") for c in categories) >= 5
