from __future__ import annotations

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("shopping-assistant-mcp")


@mcp.tool()
def recommend_products_tool(user_pref: str) -> dict:
    """Recommend products based on customer preference inputs."""
    return {"products": ["AeroDesk Laptop", "CloudKey Mouse"], "reasoning": "Price and feature fit"}


if __name__ == "__main__":
    mcp.run()
