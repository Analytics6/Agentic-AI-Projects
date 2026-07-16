from __future__ import annotations

from typing import Any

from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from shared.config import settings
from shared.vector_store import VectorStoreManager

app = FastAPI(title="Enterprise Document Q&A System")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class AskRequest(BaseModel):
    question: str


@app.get("/health")
def health_check() -> dict[str, Any]:
    return {"status": "ok", "project": "doc-qa", "model": settings.openai_model}


@app.get("/")
def root() -> dict[str, Any]:
    return {"project": "doc-qa", "status": "running", "routes": ["/health", "/ingest", "/ask"]}


@app.post("/ingest")
async def ingest_documents(files: list[UploadFile] = File(...)) -> dict[str, Any]:
    collected: list[str] = []
    for upload in files:
        content = await upload.read()
        text = content.decode("utf-8", errors="ignore")
        collected.append(text)

    manager = VectorStoreManager(collection_name="doc_qa")
    docs = []
    for text in collected:
        docs.extend(manager.split_documents(text))

    stored = manager.add_documents(docs)
    return {
        "status": "ingested",
        "files": len(collected),
        "chunks": len(docs),
        "store_size": len(stored) if isinstance(stored, list) else len(docs),
    }


@app.post("/ask")
def ask_question(payload: AskRequest) -> dict[str, Any]:
    manager = VectorStoreManager(collection_name="doc_qa")
    results = manager.similarity_search(payload.question, k=4)

    context = [item.page_content for item in results]
    context_text = " ".join(context)
    answer = (
        f"Based on the provided knowledge base, the most relevant material points to: {payload.question}. "
        f"The grounded answer should be derived from: {context_text[:500]}"
        if context
        else f"No matching context was found for: {payload.question}."
    )

    return {
        "answer": answer,
        "sources": [item.metadata for item in results],
        "context": context,
    }
