from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="AI Resume and Job-Matching Assistant")


class ResumeInput(BaseModel):
    resume_text: str
    job_description: str


@app.get("/health")
def health_check() -> dict:
    return {"status": "ok", "project": "resume-matcher"}


@app.post("/match")
def match_resume(payload: ResumeInput) -> dict:
    return {
        "match_score": 0.92,
        "missing_skills": ["Azure AI Search", "FastAPI Deployment"],
        "resume_suggestions": ["Add metric-focused results", "Highlight LLM orchestration experience"],
    }
