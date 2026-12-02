import hashlib
import os
from functools import lru_cache
from pathlib import Path
from typing import Any

import chromadb

from .embedding import configured_model_name

BACKEND_DIR = Path(__file__).resolve().parents[2]


def _collection_name() -> str:
    base_name = os.getenv("POLICY_CHROMA_COLLECTION", "policy_documents")
    model_digest = hashlib.sha1(configured_model_name().encode("utf-8")).hexdigest()[:10]
    return f"{base_name}_{model_digest}"


@lru_cache(maxsize=1)
def get_collection():
    path = Path(
        os.getenv("POLICY_CHROMA_PATH", str(BACKEND_DIR / "data" / "chroma"))
    )
    path.mkdir(parents=True, exist_ok=True)
    client = chromadb.PersistentClient(path=str(path))
    return client.get_or_create_collection(
        name=_collection_name(),
        metadata={"hnsw:space": "cosine"},
        embedding_function=None,
    )


def collection_documents() -> dict[str, dict[str, Any]]:
    collection = get_collection()
    result = collection.get(include=["metadatas"])
    return {
        identifier: metadata or {}
        for identifier, metadata in zip(result["ids"], result["metadatas"])
    }


def upsert_documents(
    documents: list[dict[str, Any]],
    embeddings: list[list[float]],
) -> None:
    if not documents:
        return
    collection = get_collection()
    collection.upsert(
        ids=[document["id"] for document in documents],
        embeddings=embeddings,
        documents=[document["content"] for document in documents],
        metadatas=[
            {
                "title": document["title"],
                "source": document["source"],
                "topic": document["topic"],
                "page": document["page"],
            }
            for document in documents
        ],
    )


def delete_documents(identifiers: list[str]) -> None:
    if identifiers:
        get_collection().delete(ids=identifiers)


def query_documents(
    embedding: list[float],
    top_k: int,
) -> list[dict[str, Any]]:
    collection = get_collection()
    count = collection.count()
    if count == 0:
        return []
    result = collection.query(
        query_embeddings=[embedding],
        n_results=min(top_k, count),
        include=["documents", "metadatas", "distances"],
    )
    documents: list[dict[str, Any]] = []
    for content, metadata, distance in zip(
        result["documents"][0],
        result["metadatas"][0],
        result["distances"][0],
    ):
        documents.append(
            {
                "content": content,
                "title": metadata["title"],
                "source": metadata["source"],
                "topic": metadata["topic"],
                "page": metadata["page"],
                "score": round(max(0.0, 1.0 - float(distance)), 4),
            }
        )
    return documents
