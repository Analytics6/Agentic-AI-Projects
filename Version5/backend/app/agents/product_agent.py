import re

from .common import AgentResult, load_prompt
from ..database import connect


def run(question: str, customer_id: int) -> AgentResult:
    del customer_id
    terms = [
        term
        for term in re.findall(r"[a-zA-Z]{4,}", question.lower())
        if term not in {"product", "price", "stock", "available", "recommend"}
    ]
    with connect() as connection:
        products = connection.execute(
            "SELECT name, category, price, stock FROM products ORDER BY id LIMIT 1000"
        ).fetchall()
    matches = [
        product
        for product in products
        if not terms
        or any(
            term in product["name"].lower() or term in product["category"].lower()
            for term in terms
        )
    ][:5]
    if not matches:
        context = "No direct product match was found. Ask what category, style, or budget the customer prefers."
    else:
        context = "Catalog matches: " + "; ".join(
            f"{item['name']} ({item['category']}) ${item['price']:.2f}, "
            f"{item['stock']} in stock"
            for item in matches
        )
    return AgentResult("product", context, load_prompt("product"))
