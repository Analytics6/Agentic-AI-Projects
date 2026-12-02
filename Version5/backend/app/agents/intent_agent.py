def run(question: str) -> str:
    question = question.lower()
    if any(word in question for word in ("return", "refund", "exchange", "damaged")):
        return "returns"
    if any(word in question for word in ("order", "delivery", "tracking", "shipped")):
        return "order"
    if any(word in question for word in ("product", "price", "stock", "available", "recommend")):
        return "product"
    if any(word in question for word in ("points", "loyalty", "rewards", "membership")):
        return "loyalty"
    return "policy"
