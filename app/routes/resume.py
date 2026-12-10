import logging

from fastapi import APIRouter, Form, HTTPException, UploadFile

from app.schemas.resume import ResumeAnalysisResult, RewriteRequest, RewriteResult
from app.services.coach import rewrite_bullets
from app.services.llm import LlmError, generate_structured
from app.services.embeddings import embed_texts
from app.services.jd_matcher import match_requirements
from app.services.keyword_matcher import build_target_keywords, match_keywords
from app.services.rag_scorer import RagServiceError, generate_rag_analysis
from app.services.section_parser import extract_contact_info, parse_sections
from app.services.text_extraction import UnsupportedResumeFormatError, extract_text

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/resume", tags=["resume"])
MAX_FILE_BYTES = 5 * 1024 * 1024


def _compare_with_job_description(resume_text: str, job_description):
    """Semantic coverage of the job description. Optional: scoring still works without it."""
    if not job_description or not job_description.strip():
        return None
    try:
        return match_requirements(resume_text, job_description, embed_texts)
    except Exception:  # noqa: BLE001
        logger.warning("Job description matching failed; continuing without it", exc_info=True)
        return None


@router.post("/analyze", response_model=ResumeAnalysisResult)
async def analyze_resume(
    file: UploadFile,
    jobDescription: str | None = Form(default=None),
    targetRole: str | None = Form(default=None),
):
    file_bytes = await file.read()
    if not file_bytes:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")
    if len(file_bytes) > MAX_FILE_BYTES:
        raise HTTPException(status_code=413, detail="File is larger than 5 MB.")

    try:
        resume_text = extract_text(file_bytes, file.content_type or "", file.filename or "")
    except UnsupportedResumeFormatError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    if len(resume_text.strip()) < 50:
        raise HTTPException(
            status_code=400,
            detail="Couldn't extract readable text from this file — it may be scanned/image-based. Please upload a text-based PDF or .docx.",
        )

    sections = parse_sections(resume_text)
    contact_info = extract_contact_info(resume_text)

    target_keywords, _source = build_target_keywords(jobDescription, targetRole)
    keyword_matches, missing_keywords = match_keywords(resume_text, target_keywords)

    jd_match = _compare_with_job_description(resume_text, jobDescription)

    try:
        rag_result = generate_rag_analysis(
            resume_text=resume_text,
            sections=sections,
            contact_info=contact_info,
            target_role=targetRole,
            job_description=jobDescription,
            keyword_matches=keyword_matches,
            missing_keywords=missing_keywords,
            jd_match=jd_match,
        )
    except RagServiceError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc

    return ResumeAnalysisResult(
        resumeText=resume_text,
        overallScore=rag_result["overallScore"],
        atsScore=rag_result["atsScore"],
        sections=rag_result["sections"],
        keywords=keyword_matches,
        missingKeywords=missing_keywords,
        suggestions=rag_result["suggestions"],
        jdMatch=jd_match,
    )


@router.post("/rewrite", response_model=RewriteResult)
def rewrite(request: RewriteRequest):
    try:
        return rewrite_bullets(request, generate_structured)
    except LlmError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
