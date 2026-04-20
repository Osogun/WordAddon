"""Vector store interface definitions.

Purpose:
- Define provider-agnostic retrieval contract.
- Avoid vendor lock-in at the architecture boundary.
"""
from __future__ import annotations

from abc import ABC, abstractmethod


class VectorStore(ABC):
    """Abstract vector store interface."""

    @abstractmethod
    def add(self, item_id: str, vector: list[float], metadata: dict, text: str) -> None:
        """Add a vectorized chunk and metadata into store."""

    @abstractmethod
    def query(self, vector: list[float], top_k: int) -> list[dict]:
        """Retrieve top_k nearest chunk entries."""

    @abstractmethod
    def delete_by_source(self, source_id: str) -> None:
        """Delete all chunks associated with a source."""
