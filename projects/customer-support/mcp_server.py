from __future__ import annotations

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("customer-support-mcp")


@mcp.tool()
def classify_intent_tool(message: str) -> dict:
    """Classify the customer intent in a support message."""
    return {"intent": "billing", "confidence": 0.91}


@mcp.tool()
def create_ticket_tool(issue_summary: str) -> dict:
    """Create a support ticket record for unresolved issues."""
    return {"ticket_id": "SUP-1001", "status": "open"}


if __name__ == "__main__":
    mcp.run()
