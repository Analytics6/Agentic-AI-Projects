# Project 1 Walkthrough: Enterprise Document Q&A System

## 1. Purpose

This project creates a production-grade RAG assistant that answers questions from company PDFs, policies, manuals, and documents while preserving traceability through citation-aware retrieval.

## 2. Architecture

- Ingestion API: accepts uploaded documents.
- Extraction layer: reads PDF, DOCX, TXT, and CSV content.
- Cleaning layer: normalizes whitespace, tables, and encoding issues.
- Chunking layer: splits content into meaningful semantic slices.
- Embedding layer: creates vector representations using OpenAI embeddings.
- Vector store: ChromaDB persistence with semantic search.
- Retrieval layer: fetches the most relevant context chunks for user prompts.
- LLM layer: uses a grounded model to answer with citations.
- UI and deployment: Streamlit or React front end, containerized for Azure.

## 3. Production Design

Use Azure Blob Storage for document uploads, ChromaDB or Azure AI Search for vector storage, and Azure OpenAI for embeddings and answer generation. Add managed identity, role-based authentication, and audit logs for enterprise use.

## 4. MCP Server Role

The included MCP server exposes retrieval and answer-generation tools to external orchestrators or agent workflows.

## 5. Azure DevOps Deployment Approach

Proposed pipeline stages:

1. Build container image
2. Run unit and endpoint smoke tests
3. Publish artifact
4. Deploy to Azure App Service or Azure Container Apps

## 6. Key Extensions

- support plain-text, PDF, DOCX, and CSV ingestion
- source citation per answer
- multi-tenant authorization
- monitoring via App Insights
