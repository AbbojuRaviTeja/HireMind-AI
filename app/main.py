from fastapi import FastAPI

from app.routes.resume import router as resume_router

app = FastAPI(title="HireMind AI Service")

app.include_router(resume_router)


@app.get("/")
def root():
    return {"message": "HireMind AI Service"}
