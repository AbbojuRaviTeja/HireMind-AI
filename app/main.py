from fastapi import Depends, FastAPI

from app.routes.interview import router as interview_router
from app.routes.resume import router as resume_router
from app.security import require_api_key

app = FastAPI(title="HireMind AI Service")

app.include_router(resume_router, dependencies=[Depends(require_api_key)])
app.include_router(interview_router, dependencies=[Depends(require_api_key)])


@app.get("/")
def root():
    return {"message": "HireMind AI Service"}
