"""Gemini embedding function for ChromaDB (gemini-embedding-001, 3072-dim)."""
from __future__ import annotations
import os
import time
import google.genai as genai
from google.genai import types

EMBED_MODEL = "models/gemini-embedding-001"
_client = None


def _get_client():
    global _client
    if _client is None:
        _client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    return _client


class GeminiEmbedder:
    """ChromaDB-compatible embedding function backed by Gemini."""

    def __init__(self, task_type: str = "RETRIEVAL_DOCUMENT"):
        self.task_type = task_type

    def name(self) -> str:
        return "gemini-embedding-001"

    def _embed_batch(self, texts: list[str], task_type: str) -> list[list[float]]:
        for attempt in range(4):
            try:
                r = _get_client().models.embed_content(
                    model=EMBED_MODEL,
                    contents=texts,
                    config=types.EmbedContentConfig(task_type=task_type),
                )
                return [list(emb.values) for emb in r.embeddings]
            except Exception:
                if attempt == 3:
                    raise
                time.sleep(1.5 * (attempt + 1))

    def __call__(self, input):  # noqa: A002
        return self._embed_batch(list(input), self.task_type)

    def embed_documents(self, input):  # noqa: A002
        return self._embed_batch(list(input), "RETRIEVAL_DOCUMENT")

    def embed_query(self, input):  # noqa: A002
        items = input if isinstance(input, (list, tuple)) else [input]
        return self._embed_batch(list(items), "RETRIEVAL_QUERY")[0]
