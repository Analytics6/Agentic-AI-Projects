# 1. Enterprise Document Q&A System

## Objective

Build a production-ready retrieval-augmented generation (RAG) application that answers questions from enterprise PDFs, DOCX, TXT, and CSV files.

## End-to-End Workflow

1. Upload documents through a web or API interface.
2. Extract text from supported document types.
3. Clean and normalize content.
4. Split content into semantic chunks.
5. Generate embeddings with OpenAI or Azure OpenAI.
6. Store vectors in ChromaDB.
7. Search for relevant context.
8. Pass retrieved context into an LLM to generate grounded responses.
9. Attach source citations.
10. Containerize and deploy through Azure-friendly infrastructure.

## Tech Stack

- Python
- FastAPI
- Streamlit
- LangChain
- ChromaDB
- OpenAI embeddings and chat models

## Folder Contents

- `app.py` – FastAPI API and ingest/query endpoints
- `mcp_server.py` – Model Context Protocol server abstraction for tool exposure
- `requirements.txt` – Runtime dependencies
- `Dockerfile` – container image definition
- `.env.example` – environment variables

## Project Notes

This version is intentionally structured as a strong starter for production hardening. It can be extended with Azure AI Search, authentication, role-based access control, and enterprise audit logging.
