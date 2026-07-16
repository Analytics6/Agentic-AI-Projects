from __future__ import annotations

from pathlib import Path
from typing import Any

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from shared.config import settings

try:
    from langchain_chroma import Chroma
    from langchain_openai import OpenAIEmbeddings
except Exception:  # pragma: no cover - optional dependencies during local setup
    Chroma = None
    OpenAIEmbeddings = None


class VectorStoreManager:
    def __init__(self, collection_name: str = "default") -> None:
        self.collection_name = collection_name
        self.persist_directory = Path(settings.chroma_persist_directory)
        self.persist_directory.mkdir(parents=True, exist_ok=True)
        self._local_docs: list[Document] = []

        self.embedding_function = None
        if settings.openai_api_key and OpenAIEmbeddings is not None:
            self.embedding_function = OpenAIEmbeddings(
                model=settings.embedding_model,
                api_key=settings.openai_api_key,
            )

    def build_store(self):
        if self.embedding_function is not None and Chroma is not None:
            return Chroma(
                collection_name=self.collection_name,
                embedding_function=self.embedding_function,
                persist_directory=str(self.persist_directory),
            )
        return None

    def split_documents(self, text: str, chunk_size: int = 800, chunk_overlap: int = 100):
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )
        return splitter.create_documents([text])

    def add_documents(self, documents: list[Document]):
        if not documents:
            return []

        self._local_docs.extend(documents)
        vector_store = self.build_store()
        if vector_store is not None:
            vector_store.add_documents(documents)
            vector_store.persist()
            return list(documents)
        return list(documents)

    def similarity_search(self, query: str, k: int = 4):
        vector_store = self.build_store()
        if vector_store is not None:
            return vector_store.similarity_search(query, k=k)

        query_lower = query.lower()
        scored = []
        for document in self._local_docs:
            content = document.page_content.lower()
            score = sum(1 for token in query_lower.split() if token in content)
            scored.append((score, document))

        scored.sort(key=lambda item: item[0], reverse=True)
        return [document for _, document in scored[:k]]
