# Version 5 — End-to-end policy RAG support

Version 5 extends the retail-support demo with a complete local policy-RAG
path. It uses ChromaDB for persistent vector search and a configurable
Sentence Transformers model for embeddings. **Only the store-policy specialist
uses RAG**; order, product, returns, and loyalty retain their existing
specialist logic.

The index combines policy PDFs with the five seeded policy records (shipping,
returns, refunds, payments, and contact). PDF citations include the relative
file path and page. The repository includes 50 one-page synthetic policy PDFs
under `backend/data/policy/`; they are generated demo data, not real store
policies.

## Project layout

```text
Version5/
├── backend/
│   ├── app/
│   │   ├── graph.py               # LangGraph routing and stream orchestration
│   │   ├── agents/                 # One Python module per graph agent
│   │   │   ├── intent_agent.py
│   │   │   ├── order_agent.py
│   │   │   ├── product_agent.py
│   │   │   ├── returns_agent.py
│   │   │   ├── loyalty_agent.py
│   │   │   ├── policy_agent.py
│   │   │   ├── response_agent.py
│   │   │   └── prompts/            # Each agent has its own prompt directory
│   │   ├── rag/
│   │   │   ├── chroma.py          # Persistent Chroma collection operations
│   │   │   ├── embedding.py       # Configurable local embedding model
│   │   │   ├── ingest.py          # Offline index build / warm-up command
│   │   │   ├── pdf_loader.py      # PDF extraction and overlapping chunks
│   │   │   └── policy_retrieval.py
│   │   ├── database.py
│   │   └── main.py                # Authenticated REST and SSE endpoints
│   ├── data/policy/               # 50 generated PDF demo policies
│   ├── sql/                       # SQLite schema and demo seed data
│   └── tests/
└── frontend/
    └── src/                       # React sign-in, chat, progress, citations
```

## Run locally

Requirements: Python 3.10+, Node.js 18+, and npm.

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Build and warm the index from the supplied synthetic PDFs:

```bash
python -m app.rag.ingest
uvicorn app.main:app --reload
```

The first ingestion downloads the configured embedding model if it is not
cached. Indexing happens before customer queries so normal policy retrieval
does not parse or re-embed the complete PDF corpus. The app creates its SQLite
demo database on startup.

### Frontend

In another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open <http://localhost:5173>. Demo sign-in: `demo@retail.test` /
`Demo123!`. API documentation is at <http://127.0.0.1:8000/docs>.

## RAG pipeline

1. `pdf_loader.py` extracts PDF text page by page and creates overlapping
   chunks. The chunk size and overlap are configurable.
2. `embedding.py` embeds those chunks using the local model selected by
   `POLICY_EMBEDDING_MODEL`.
3. `chroma.py` stores vectors and source metadata in a persistent collection.
   Collection names are isolated by embedding model to avoid mixing vector
   dimensions.
4. `policy_retrieval.py` selects the top matching passages and measures
   retrieval latency. The policy agent grounds its response on those passages
   and returns them as citations.

RAG runs only when routing selects `policy_agent` or when calling
`POST /agents/policy`. Other chat routes return no policy-RAG citations.

## Configuration

| Variable | Default | Description |
|---|---|---|
| `POLICY_PDF_DIR` | `backend/data/policy` | Source directory, searched recursively for PDFs. |
| `POLICY_CHROMA_PATH` | `backend/data/chroma` | Persistent local vector database. |
| `POLICY_EMBEDDING_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Local embedding model identifier. |
| `POLICY_RAG_TOP_K` | `4` | Number of policy passages returned per query. |
| `POLICY_CHUNK_SIZE` | `1000` | Approximate characters per PDF chunk. |
| `POLICY_CHUNK_OVERLAP` | `150` | Overlap between adjacent chunks. |

`retrieval_ms` is returned with each citation to make the retrieval portion of
the response measurable. Warm the model and index before timing; a cold model
download/index build and an optional remote LLM call are outside that retrieval
measurement and cannot be guaranteed to complete within a fixed eight-second
end-to-end budget.

## API and checks

- `POST /auth/login` authenticates and returns a bearer token.
- `POST /chat` answers one turn; `POST /chat/stream` streams graph progress
  and returns policy citations when the policy specialist is selected.
- `POST /agents/policy` runs the policy RAG specialist directly.
- `GET /chat/history` returns the authenticated user's saved messages.

Run backend tests from `backend/`:

```bash
python -m unittest discover -s tests -v
```

Build the frontend from `frontend/`:

```bash
npm run build
```
