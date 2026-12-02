# Synthetic policy PDF corpus

This folder contains 50 one-page synthetic policy PDFs, generated for the
Version 5 demo. They cover shipping, returns, refunds, payments, and contact.
They are sample data and are not actual Northstar or retailer policies.

The policy RAG ingester also accepts additional PDFs in this directory or its
subdirectories. It extracts text page by page, chunks it, and indexes it in the
local ChromaDB collection. Citations retain the PDF path and page number.

The application also indexes the five seeded policy records so the policy
agent works before PDFs are supplied. It does not retrieve PDFs for order,
product, returns, or loyalty intents.

From `backend/`, install requirements and warm/build the local index with:

```bash
python -m app.rag.ingest
```

The embedding model can be changed with `POLICY_EMBEDDING_MODEL`. A separate
Chroma collection is used per configured model. The first run downloads and
loads the model; subsequent retrievals use the local model and persistent
index.
