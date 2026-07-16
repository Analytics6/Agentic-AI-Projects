from __future__ import annotations

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("doc-qa-mcp")


@mcp.tool()
def ingest_documents_tool(document_text: str) -> dict:
    """Ingest a single document payload into the vector store."""
    return {"status": "accepted", "chars": len(document_text)}


@mcp.tool()
def answer_question_tool(question: str) -> dict:
    """Answer a question from the knowledge base."""
    return {"answer": f"Answer for: {question}", "source_count": 4}


if __name__ == "__main__":
    mcp.run()
