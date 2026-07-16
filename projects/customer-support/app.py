from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Generative AI Customer Support Chatbot")


class ChatRequest(BaseModel):
    message: str


@app.get("/health")
def health_check() -> dict:
    return {"status": "ok", "project": "customer-support"}


@app.post("/chat")
def chat(payload: ChatRequest) -> dict:
    return {
        "intent": "refund_request",
        "sentiment": "neutral",
        "response": "I can help you with refund and policy guidance.",
        "ticket_created": False,
    }
