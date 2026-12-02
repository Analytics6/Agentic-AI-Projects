import hashlib
import os
import threading
import time
from typing import Any

from ..database import connect
from .chroma import (
    collection_documents,
    delete_documents,
    query_documents,
    upsert_documents,
)
from .embedding import embed_texts
from .pdf_loader import load_policy_pdfs

_index_lock = threading.Lock()
_index_synced = False


def _policy_database_documents() -> list[dict[str, Any]]:
    with connect() as connection:
        rows = connection.execute(
            "SELECT id, topic, details FROM support_policies ORDER BY id"
        ).fetchall()
    return [
        {
            "id": (
                f"seed-policy:{row['id']}:"
                f"{hashlib.sha256(row['details'].encode('utf-8')).hexdigest()[:16]}"
            ),
            "title": row["topic"].title(),
            "source": f"policy database/{row['topic']}",
            "topic": row["topic"],
            "page": 0,
            "content": row["details"],
        }
        for row in rows
    ]


def _sync_policy_index() -> None:
    global _index_synced
    if _index_synced:
        return
    with _index_lock:
        if _index_synced:
            return

        documents = _policy_database_documents() + load_policy_pdfs(
            chunk_size=int(os.getenv("POLICY_CHUNK_SIZE", "1000")),
            overlap=int(os.getenv("POLICY_CHUNK_OVERLAP", "150")),
        )
        current_ids = {document["id"] for document in documents}
        existing = collection_documents()
        stale_ids = [
            identifier
            for identifier in existing
            if identifier.startswith(("pdf:", "seed-policy:"))
            and identifier not in current_ids
        ]
        delete_documents(stale_ids)

        new_documents = [
            document for document in documents if document["id"] not in existing
        ]
        if new_documents:
            vectors = embed_texts(
                [f"{document['title']}. {document['content']}" for document in new_documents]
            )
            upsert_documents(new_documents, vectors)
        _index_synced = True


def retrieve_policies(question: str, top_k: int | None = None) -> list[dict[str, Any]]:
    if not question.strip():
        return []
    started_at = time.perf_counter()
    _sync_policy_index()
    query_vector = embed_texts([question])[0]
    configured_top_k = int(os.getenv("POLICY_RAG_TOP_K", "4"))
    matches = query_documents(query_vector, top_k or configured_top_k)
    elapsed_ms = round((time.perf_counter() - started_at) * 1000, 2)
    for match in matches:
        match["retrieval_ms"] = elapsed_ms
    return matches
