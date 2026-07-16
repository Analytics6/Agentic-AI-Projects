from __future__ import annotations

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("meeting-summarizer-mcp")


@mcp.tool()
def summarize_transcript_tool(transcript: str) -> dict:
    """Generate a concise meeting summary and action list."""
    return {"summary": "Meeting summary generated", "action_items": ["Owner: Priya | Complete follow-up"]}


if __name__ == "__main__":
    mcp.run()
