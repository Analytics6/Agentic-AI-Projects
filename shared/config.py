import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass
class AppSettings:
    app_title: str = os.getenv("APP_TITLE", "Agentic AI Project")
    model_provider: str = os.getenv("MODEL_PROVIDER", "openai").lower()
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    openai_model: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    embedding_model: str = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")
    chroma_persist_directory: str = os.getenv("CHROMA_PERSIST_DIRECTORY", "./data/chroma")

    hf_token: str = os.getenv("HF_TOKEN", "")
    hf_chat_model: str = os.getenv(
        "HUGGINGFACE_CHAT_MODEL",
        "mistralai/Mistral-7B-Instruct-v0.2",
    )
    hf_embedding_model: str = os.getenv(
        "HUGGINGFACE_EMBED_MODEL",
        "sentence-transformers/all-MiniLM-L6-v2",
    )

    llm_backend: str = os.getenv("LLM_BACKEND", model_provider)
    vector_backend: str = os.getenv("VECTOR_BACKEND", "chroma")
    rag_search_k: int = int(os.getenv("RAG_SEARCH_K", "4"))

    def is_openai_enabled(self) -> bool:
        return self.model_provider == "openai" and bool(self.openai_api_key)

    def is_huggingface_enabled(self) -> bool:
        return self.model_provider == "huggingface" and bool(self.hf_token)

    def resolved_chat_model(self) -> str:
        if self.model_provider == "huggingface":
            return self.hf_chat_model
        return self.openai_model

    def resolved_embedding_model(self) -> str:
        if self.model_provider == "huggingface":
            return self.hf_embedding_model
        return self.embedding_model


settings = AppSettings()
