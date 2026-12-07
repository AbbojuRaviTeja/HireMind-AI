import io

import docx
import fitz  # PyMuPDF


class UnsupportedResumeFormatError(Exception):
    pass


def extract_text(file_bytes: bytes, content_type: str, filename: str) -> str:
    name = (filename or "").lower()

    if content_type == "application/pdf" or name.endswith(".pdf"):
        return _extract_pdf(file_bytes)

    if (
        content_type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        or name.endswith(".docx")
    ):
        return _extract_docx(file_bytes)

    if content_type == "application/msword" or name.endswith(".doc"):
        raise UnsupportedResumeFormatError(
            "Legacy .doc files aren't supported yet — please upload a PDF or .docx file."
        )

    raise UnsupportedResumeFormatError("Only PDF and .docx resumes are supported.")


def _extract_pdf(file_bytes: bytes) -> str:
    text_parts = []
    with fitz.open(stream=file_bytes, filetype="pdf") as pdf:
        for page in pdf:
            text_parts.append(page.get_text())
    return "\n".join(text_parts).strip()


def _extract_docx(file_bytes: bytes) -> str:
    document = docx.Document(io.BytesIO(file_bytes))
    return "\n".join(p.text for p in document.paragraphs).strip()
