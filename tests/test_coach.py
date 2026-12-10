import pytest
from fastapi.testclient import TestClient

from app import config
from app.main import app
from app.schemas.interview import Exchange, FeedbackRequest
from app.schemas.resume import RewriteRequest
from app.services.coach import NO_ANSWER_FEEDBACK, interview_feedback, rewrite_bullets
from app.services.llm import LlmError


def _request(*answers):
    return FeedbackRequest(
        role="software-engineer",
        difficulty="beginner",
        exchanges=[Exchange(question=f"Q{i}", answer=a) for i, a in enumerate(answers)],
    )


def _fake(scores):
    def generate(_system, _user, schema):
        return schema(
            answers=[{"index": i, "score": s, "feedback": "specific"} for i, s in scores.items()],
            strengths=["Clear"],
            improvements=["More detail"],
        )

    return generate


def test_overall_score_is_the_average_and_unanswered_counts_as_zero():
    result = interview_feedback(_request("good answer", "", "ok answer"), _fake({0: 90, 2: 60}))
    assert [q.score for q in result.questionFeedback] == [90, 0, 60]
    assert result.questionFeedback[1].feedback == NO_ANSWER_FEEDBACK
    assert result.overallScore == 50


def test_nothing_answered_never_calls_the_model():
    def explode(*_):
        raise AssertionError("model should not be called")

    result = interview_feedback(_request("", "  "), explode)
    assert result.overallScore == 0 and result.strengths == []


def test_incomplete_model_output_is_an_error():
    with pytest.raises(LlmError):
        interview_feedback(_request("a", "b"), _fake({0: 80}))


def test_rewrite_keeps_originals_in_order():
    def generate(_s, _u, schema):
        return schema(items=[{"index": 1, "improved": "B2", "reason": "r"}, {"index": 0, "improved": "A2", "reason": "r"}])

    result = rewrite_bullets(RewriteRequest(bullets=["A", "B"]), generate)
    assert [(b.original, b.improved) for b in result.bullets] == [("A", "A2"), ("B", "B2")]


def test_api_key_is_enforced_only_when_configured(monkeypatch):
    client = TestClient(app)
    body = {"role": "designer", "difficulty": "beginner", "exchanges": [{"question": "Q", "answer": ""}]}

    monkeypatch.setattr(config, "AI_SERVICE_API_KEY", "")
    assert client.post("/interview/feedback", json=body).status_code == 200

    monkeypatch.setattr(config, "AI_SERVICE_API_KEY", "s3cret")
    assert client.post("/interview/feedback", json=body).status_code == 401
    assert client.post("/interview/feedback", json=body, headers={"X-API-Key": "wrong"}).status_code == 401
    assert client.post("/interview/feedback", json=body, headers={"X-API-Key": "s3cret"}).status_code == 200
    assert client.get("/").status_code == 200
