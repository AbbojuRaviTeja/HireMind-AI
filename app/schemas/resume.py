from typing import List, Literal, Optional

from pydantic import BaseModel


class KeywordMatch(BaseModel):
    keyword: str
    found: bool
    importance: Literal["high", "medium", "low"]


class ResumeSection(BaseModel):
    name: str
    score: int
    feedback: str


class ResumeAnalysisResult(BaseModel):
    resumeText: str
    overallScore: int
    atsScore: int
    sections: List[ResumeSection]
    keywords: List[KeywordMatch]
    missingKeywords: List[str]
    suggestions: List[str]


class ResumeAnalyzeRequest(BaseModel):
    jobDescription: Optional[str] = None
    targetRole: Optional[str] = None
