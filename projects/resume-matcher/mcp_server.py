from __future__ import annotations

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("resume-matcher-mcp")


@mcp.tool()
def analyze_resume_tool(resume_text: str) -> dict:
    """Analyze a resume and extract candidate strengths."""
    return {"skills_found": ["Python", "LangChain"], "experience_summary": "Strong AI engineering profile"}


@mcp.tool()
def generate_cover_letter_tool(job_title: str, candidate_summary: str) -> dict:
    """Generate a tailored cover letter draft."""
    return {"cover_letter": f"Detailed cover letter draft for {job_title}"}


if __name__ == "__main__":
    mcp.run()
