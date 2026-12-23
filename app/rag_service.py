from pathlib import Path
import re
from typing import List, Dict

DOCS_DIR = Path(__file__).resolve().parent.parent / "docs"

def _tokenize(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", text.lower()))

def load_documents() -> List[Dict[str, str]]:
    chunks = []
    if not DOCS_DIR.exists():
        return chunks
    for md_file in DOCS_DIR.glob("*.md"):
        content = md_file.read_text(encoding="utf-8")
        chunks.append({
            "source": md_file.name,
            "content": content.strip()
        })
    return chunks

def retrieve_context(query: str, top_k: int = 2) -> List[Dict[str, str]]:
    query_tokens = _tokenize(query)
    docs = load_documents()
    scored = []

    for doc in docs:
        doc_tokens = _tokenize(doc["content"])
        score = len(query_tokens & doc_tokens)
        if score > 0:
            scored.append((score, doc))

    scored.sort(key=lambda x: x[0], reverse=True)
    return [item[1] for item in scored[:top_k]]