import hashlib
import os
import re
from pathlib import Path
from typing import Any

from pypdf import PdfReader

BACKEND_DIR = Path(__file__).resolve().parents[2]


def policy_pdf_directory() -> Path:
    return Path(
        os.getenv("POLICY_PDF_DIR", str(BACKEND_DIR / "data" / "policy"))
    )


def _split_text(text: str, chunk_size: int, overlap: int) -> list[str]:
    normalized = re.sub(r"\s+", " ", text).strip()
    if not normalized:
        return []
    chunks: list[str] = []
    start = 0
    while start < len(normalized):
        end = min(start + chunk_size, len(normalized))
        if end < len(normalized):
            boundary = normalized.rfind(" ", start, end)
            if boundary > start:
                end = boundary
        chunks.append(normalized[start:end].strip())
        if end == len(normalized):
            break
        start = max(start + 1, end - overlap)
    return [chunk for chunk in chunks if chunk]


def load_policy_pdfs(
    chunk_size: int = 1000,
    overlap: int = 150,
) -> list[dict[str, Any]]:
    if chunk_size < 1 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("PDF chunk overlap must be non-negative and smaller than chunk size.")

    directory = policy_pdf_directory()
    if not directory.exists():
        return []

    documents: list[dict[str, Any]] = []
    for pdf_path in sorted(directory.rglob("*.pdf")):
        reader = PdfReader(str(pdf_path))
        relative_path = pdf_path.relative_to(directory).as_posix()
        title = pdf_path.stem.replace("_", " ").replace("-", " ").title()
        for page_number, page in enumerate(reader.pages, start=1):
            page_text = page.extract_text() or ""
            for chunk_number, content in enumerate(
                _split_text(page_text, chunk_size, overlap),
                start=1,
            ):
                digest = hashlib.sha256(content.encode("utf-8")).hexdigest()[:16]
                documents.append(
                    {
                        "title": title,
                        "source": f"{relative_path}#page={page_number}",
                        "topic": pdf_path.parent.name if pdf_path.parent != directory else title,
                        "page": page_number,
                        "content": content,
                        "id": (
                            f"pdf:{relative_path}:{page_number}:"
                            f"{chunk_number}:{digest}"
                        ),
                    }
                )
    return documents
