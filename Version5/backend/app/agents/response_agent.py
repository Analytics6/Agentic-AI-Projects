import os
from typing import Any

import httpx


def run(question: str, context: str, system_prompt: str) -> dict[str, str]:
    token = os.getenv("OPENAI_API_KEY")
    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    if not token:
        answer = (
            f"{context} "
            "This response uses the local demo knowledge base. Set OPENAI_API_KEY to enable "
            "OpenAI model-generated answers."
        )
        return {"answer": answer, "llm_mode": "local-demo"}

    response = httpx.post(
        "https://api.openai.com/v1/chat/completions",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "model": model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {
                    "role": "user",
                    "content": f"Customer question: {question}\nVerified store context: {context}",
                },
            ],
            "temperature": 0.2,
            "max_tokens": 250,
        },
        timeout=30.0,
    )
    response.raise_for_status()
    payload: dict[str, Any] = response.json()
    answer = payload["choices"][0]["message"]["content"]
    if not isinstance(answer, str) or not answer.strip():
        raise RuntimeError("OpenAI returned an empty chat response.")
    return {"answer": answer.strip(), "llm_mode": f"openai:{model}"}
