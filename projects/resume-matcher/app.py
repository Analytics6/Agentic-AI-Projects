from __future__ import annotations

from typing import Any

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="AI Resume and Job-Matching Assistant")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ResumeInput(BaseModel):
    resume_text: str
    job_description: str


class CoverLetterRequest(BaseModel):
    role: str
    candidate_name: str
    candidate_summary: str


@app.get("/health")
def health_check() -> dict[str, Any]:
    return {"status": "ok", "project": "resume-matcher"}


@app.get("/")
def root() -> dict[str, Any]:
    return {"project": "resume-matcher", "status": "running", "routes": ["/health", "/match", "/cover-letter"]}


def _extract_skills(text: str) -> set[str]:
    text = text.lower()
    keywords = {
        "python",
        "fastapi",
        "langchain",
        "rag",
        "azure",
        "sql",
        "react",
        "javascript",
        "typescript",
        "docker",
        "kubernetes",
        "llm",
        "ai",
        "ml",
        "machine learning",
        "prompt engineering",
        "data analysis",
        "vector database",
        "chroma",
        "openai",
    }
    return {skill for skill in keywords if skill in text}


@app.post("/match")
def match_resume(payload: ResumeInput) -> dict[str, Any]:
    resume_skills = _extract_skills(payload.resume_text)
    job_skills = _extract_skills(payload.job_description)
    matched = sorted(resume_skills & job_skills)
    missing = sorted(job_skills - resume_skills)
    score = round(len(matched) / max(1, len(job_skills)), 3)

    return {
        "match_score": score,
        "matched_skills": matched,
        "missing_skills": missing,
        "resume_suggestions": [
            "Quantify achievements with business impact metrics.",
            "Add explicit LLM orchestration and deployment experience.",
            "Align the experience section to the role keywords.",
        ],
    }


@app.post("/cover-letter")
def generate_cover_letter(payload: CoverLetterRequest) -> dict[str, Any]:
    return {
        "cover_letter": (
            f"Dear Hiring Manager,\n\nI am excited to apply for the {payload.role} role. "
            f"{payload.candidate_name} brings strong hands-on experience in AI product delivery, "
            f"including {payload.candidate_summary}. I am eager to contribute to your team with a practical, "
            f"business-focused engineering mindset.\n\nSincerely,\n{payload.candidate_name}"
        )
    }
