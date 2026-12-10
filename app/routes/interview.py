from fastapi import APIRouter, HTTPException

from app.schemas.interview import FeedbackRequest, FeedbackResult, NextQuestionRequest, NextQuestionResult
from app.services.coach import interview_feedback, next_question
from app.services.llm import LlmError, generate_structured

router = APIRouter(prefix="/interview", tags=["interview"])


@router.post("/feedback", response_model=FeedbackResult)
def feedback(request: FeedbackRequest):
    try:
        return interview_feedback(request, generate_structured)
    except LlmError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc


@router.post("/next-question", response_model=NextQuestionResult)
def question(request: NextQuestionRequest):
    try:
        return next_question(request, generate_structured)
    except LlmError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
