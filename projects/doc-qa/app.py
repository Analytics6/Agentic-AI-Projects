from __future__ import annotations

from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel

from shared.config import settings
from shared.vector_store import VectorStoreManager

app = FastAPI(title="Enterprise Document Q&A System")


class AskRequest(BaseModel):
    question: str


@app.get("/health")
def health_check() -> dict:
    return {"status": "ok", "project": "doc-qa", "model": settings.openai_model}


@app.post("/ingest")
async def ingest_documents(files: list[UploadFile] = File(...)) -> dict:
    collected: list[str] = []
    for upload in files:
        content = await upload.read()
        text = content.decode("utf-8", errors="ignore")
        collected.append(text)

    manager = VectorStoreManager(collection_name="doc_qa")
    docs = []
    for text in collected:
        docs.extend(manager.split_documents(text))
    manager.add_documents(docs)
    return {"status": "ingested", "chunks": len(docs)}


@app.post("/ask")
def ask_question(payload: AskRequest) -> dict:
    manager = VectorStoreManager(collection_name="doc_qa")
    results = manager.similarity_search(payload.question, k=4)
    return {
        "answer": "Grounded answer would be generated here using retrieved context and an LLM.",
        "sources": [item.metadata for item in results],
        "context": [item.page_content for item in results],
    }
