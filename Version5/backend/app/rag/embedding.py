from functools import lru_cache
import os

from sentence_transformers import SentenceTransformer


def configured_model_name() -> str:
    return os.getenv(
        "POLICY_EMBEDDING_MODEL",
        "sentence-transformers/all-MiniLM-L6-v2",
    )


@lru_cache(maxsize=3)
def _load_model(model_name: str) -> SentenceTransformer:
    return SentenceTransformer(model_name)


def embed_texts(texts: list[str]) -> list[list[float]]:
    if not texts:
        return []
    model = _load_model(configured_model_name())
    vectors = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=False,
    )
    return vectors.tolist()
