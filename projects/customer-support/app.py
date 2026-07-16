from __future__ import annotations

from typing import Any

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Generative AI Customer Support Chatbot")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str


@app.get("/health")
def health_check() -> dict[str, Any]:
    return {"status": "ok", "project": "customer-support"}


@app.get("/")
def root() -> dict[str, Any]:
    return {"project": "customer-support", "status": "running", "routes": ["/health", "/chat", "/ticket"]}


def _classify_intent(message: str) -> str:
    lowered = message.lower()
    if any(keyword in lowered for keyword in ["refund", "charge", "billing", "invoice"]):
        return "refund_request"
    if any(keyword in lowered for keyword in ["cancel", "subscription"]):
        return "subscription_change"
    if any(keyword in lowered for keyword in ["error", "bug", "not working"]):
        return "technical_issue"
    return "general_support"


def _classify_sentiment(message: str) -> str:
    lowered = message.lower()
    if any(keyword in lowered for keyword in ["urgent", "broken", "angry", "frustrated"]):
        return "negative"
    if any(keyword in lowered for keyword in ["thanks", "happy", "great"]):
        return "positive"
    return "neutral"


@app.post("/chat")
def chat(payload: ChatRequest) -> dict[str, Any]:
    intent = _classify_intent(payload.message)
    sentiment = _classify_sentiment(payload.message)
    response = {
        "refund_request": "I can help you with the refund status and policy guidance.",
        "subscription_change": "I can guide you through the subscription modification workflow.",
        "technical_issue": "I’ve routed this as a technical support request and can help with troubleshooting.",
        "general_support": "I can help answer your general account or product question.",
    }[intent]

    return {
        "intent": intent,
        "sentiment": sentiment,
        "response": response,
        "ticket_created": sentiment == "negative" or intent == "technical_issue",
    }


@app.post("/ticket")
def create_ticket(payload: ChatRequest) -> dict[str, Any]:
    return {
        "ticket_id": "SUP-1001",
        "status": "open",
        "summary": payload.message[:160],
        "escalation_required": _classify_intent(payload.message) == "technical_issue",
    }
