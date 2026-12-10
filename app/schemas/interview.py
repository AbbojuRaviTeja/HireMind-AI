from typing import List, Literal, Optional

from pydantic import BaseModel, Field

Difficulty = Literal["beginner", "intermediate", "advanced"]


class Exchange(BaseModel):
    question: str = Field(min_length=1, max_length=2000)
    answer: str = Field(default="", max_length=8000)


class FeedbackRequest(BaseModel):
    role: str = Field(min_length=1, max_length=100)
    difficulty: Difficulty
    exchanges: List[Exchange] = Field(min_length=1, max_length=20)


class QuestionFeedback(BaseModel):
    question: str
    answer: str
    score: int
    feedback: str


class FeedbackResult(BaseModel):
    overallScore: int
    strengths: List[str]
    improvements: List[str]
    questionFeedback: List[QuestionFeedback]


class NextQuestionRequest(BaseModel):
    role: str = Field(min_length=1, max_length=100)
    difficulty: Difficulty
    history: List[Exchange] = Field(default_factory=list, max_length=20)
    resumeText: Optional[str] = Field(default=None, max_length=20000)


class NextQuestionResult(BaseModel):
    question: str
