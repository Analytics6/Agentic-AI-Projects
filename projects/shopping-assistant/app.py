from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="AI-Powered Product Recommendation and Shopping Assistant")


class ProductQuery(BaseModel):
    user_request: str


@app.get("/health")
def health_check() -> dict:
    return {"status": "ok", "project": "shopping-assistant"}


@app.post("/recommend")
def recommend(payload: ProductQuery) -> dict:
    return {
        "recommendations": [
            {"product": "AeroDesk Laptop", "score": 0.95},
            {"product": "CloudKey Mouse", "score": 0.88},
        ],
        "comparison": ["Price", "Ratings", "Features"],
    }
