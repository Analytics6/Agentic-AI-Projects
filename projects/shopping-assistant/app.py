from __future__ import annotations

from typing import Any

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="AI-Powered Product Recommendation and Shopping Assistant")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ProductQuery(BaseModel):
    user_request: str


@app.get("/health")
def health_check() -> dict[str, Any]:
    return {"status": "ok", "project": "shopping-assistant"}


@app.get("/")
def root() -> dict[str, Any]:
    return {"project": "shopping-assistant", "status": "running", "routes": ["/health", "/recommend", "/compare"]}


def _recommendation_map(request: str) -> list[dict[str, Any]]:
    lowered = request.lower()
    if "laptop" in lowered:
        return [
            {"product": "AeroDesk Laptop", "score": 0.95, "reason": "Strong performance and battery life"},
            {"product": "NovaBook Pro", "score": 0.89, "reason": "Excellent portability and display"},
        ]
    if "mouse" in lowered:
        return [
            {"product": "CloudKey Mouse", "score": 0.88, "reason": "Premium comfort and wireless efficiency"},
            {"product": "Orbit Mini", "score": 0.81, "reason": "Compact design for travel"},
        ]
    return [
        {"product": "AeroDesk Laptop", "score": 0.91, "reason": "Best overall fit"},
        {"product": "CloudKey Mouse", "score": 0.83, "reason": "Popular accessory"},
    ]


@app.post("/recommend")
def recommend(payload: ProductQuery) -> dict[str, Any]:
    recommendations = _recommendation_map(payload.user_request)
    return {
        "recommendations": recommendations,
        "comparison": ["Price", "Ratings", "Features", "Inventory Availability"],
    }


@app.post("/compare")
def compare_products(payload: ProductQuery) -> dict[str, Any]:
    recommendations = _recommendation_map(payload.user_request)
    return {
        "summary": f"Compared products best match the request: {payload.user_request}",
        "products": recommendations,
        "best_value": recommendations[0]["product"],
    }
