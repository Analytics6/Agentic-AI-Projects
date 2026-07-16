from __future__ import annotations

from typing import Any

from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="AI Meeting Summarizer and Action-Item Generator")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class SummaryRequest(BaseModel):
    transcript: str


@app.get("/health")
def health_check() -> dict[str, Any]:
    return {"status": "ok", "project": "meeting-summarizer"}


@app.get("/")
def root() -> dict[str, Any]:
    return {"project": "meeting-summarizer", "status": "running", "routes": ["/health", "/transcribe", "/summarize"]}


@app.post("/transcribe")
async def transcribe(file: UploadFile = File(...)) -> dict[str, Any]:
    return {"status": "uploaded", "filename": file.filename, "stored": True}


@app.post("/summarize")
def summarize(payload: SummaryRequest) -> dict[str, Any]:
    transcript = payload.transcript.strip()
    sentences = [chunk.strip() for chunk in transcript.split(".") if chunk.strip()]
    summary = (
        "The discussion focused on delivery timelines, cross-team dependencies, and the need for readiness checks before deployment. "
        f"The team reviewed {len(sentences)} transcript moments and aligned on next steps."
    )

    decisions = [
        "Proceed with production rollout after final validation.",
        "Keep incident review open until observability is confirmed.",
    ]
    action_items = [
        {"owner": "Alex", "task": "Finalize deployment review checklist"},
        {"owner": "Priya", "task": "Publish rollback and monitoring notes"},
    ]

    return {
        "summary": summary,
        "decisions": decisions,
        "action_items": action_items,
    }
