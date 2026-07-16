from __future__ import annotations

from pathlib import Path

from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

from shared.config import settings


class VectorStoreManager:
    def __init__(self, collection_name: str = "default") -> None:
        self.collection_name = collection_name
        self.persist_directory = Path(settings.chroma_persist_directory)
        self.persist_directory.mkdir(parents=True, exist_ok=True)
        self.embedding_function = OpenAIEmbeddings(
            model=settings.embedding_model,
            api_key=settings.openai_api_key,
        )

    def build_store(self):
        return Chroma(
            collection_name=self.collection_name,
            embedding_function=self.embedding_function,
            persist_directory=str(self.persist_directory),
        )

    def split_documents(self, text: str, chunk_size: int = 800, chunk_overlap: int = 100):
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )
        return splitter.create_documents([text])

    def add_documents(self, documents: list[Document]):
        vector_store = self.build_store()
        vector_store.add_documents(documents)
        vector_store.persist()
        return vector_store

    def similarity_search(self, query: str, k: int = 4):
        vector_store = self.build_store()
        return vector_store.similarity_search(query, k=k)
