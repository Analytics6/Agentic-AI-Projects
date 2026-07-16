from __future__ import annotations

from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel

app = FastAPI(title="AI Meeting Summarizer and Action-Item Generator")


class SummaryRequest(BaseModel):
    transcript: str


@app.get("/health")
def health_check() -> dict:
    return {"status": "ok", "project": "meeting-summarizer"}


@app.post("/transcribe")
async def transcribe(file: UploadFile = File(...)) -> dict:
    return {"status": "uploaded", "filename": file.filename}


@app.post("/summarize")
def summarize(payload: SummaryRequest) -> dict:
    return {
        "summary": "Meeting summary generated from transcript.",
        "decisions": ["Move to production on Friday"],
        "action_items": [{"owner": "Alex", "task": "Finalize deployment review"}],
    }
