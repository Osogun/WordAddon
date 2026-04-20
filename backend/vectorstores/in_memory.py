"""In-memory vector store implementation.

Purpose:
- Provide zero-dependency local retrieval for template development.
- Demonstrate how to implement the vector store interface.
"""
from __future__ import annotations

from math import sqrt

from vectorstores.base import VectorStore


class InMemoryVectorStore(VectorStore):
    """Simple in-memory vector store with cosine similarity search."""

    def __init__(self) -> None:
        """Initialize empty in-memory record list."""
        self._items: list[dict] = []

    def add(self, item_id: str, vector: list[float], metadata: dict, text: str) -> None:
        """Store a vector record."""
        self._items.append({"id": item_id, "vector": vector, "metadata": metadata, "text": text})

    def query(self, vector: list[float], top_k: int) -> list[dict]:
        """Return top_k matches ranked by cosine similarity."""
        ranked = sorted(
            self._items,
            key=lambda item: self._cosine_similarity(vector, item["vector"]),
            reverse=True,
        )
        return ranked[:top_k]

    def delete_by_source(self, source_id: str) -> None:
        """Delete all vectors whose metadata.source_id matches the provided id."""
        self._items = [i for i in self._items if i["metadata"].get("source_id") != source_id]

    @staticmethod
    def _cosine_similarity(a: list[float], b: list[float]) -> float:
        """Compute cosine similarity between vectors."""
        dot = sum(x * y for x, y in zip(a, b))
        norm_a = sqrt(sum(x * x for x in a)) or 1.0
        norm_b = sqrt(sum(y * y for y in b)) or 1.0
        return dot / (norm_a * norm_b)
