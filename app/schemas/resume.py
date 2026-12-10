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


class JdRequirementMatch(BaseModel):
    text: str
    importance: Literal["high", "medium", "low"]
    status: Literal["covered", "partial", "missing"]
    similarity: float
    evidence: Optional[str] = None


class JdMatch(BaseModel):
    matchScore: int
    requirements: List[JdRequirementMatch]
    missingRequirements: List[str]


class ResumeAnalysisResult(BaseModel):
    resumeText: str
    overallScore: int
    atsScore: int
    sections: List[ResumeSection]
    keywords: List[KeywordMatch]
    missingKeywords: List[str]
    suggestions: List[str]
    jdMatch: Optional[JdMatch] = None


class ResumeAnalyzeRequest(BaseModel):
    jobDescription: Optional[str] = None
    targetRole: Optional[str] = None
