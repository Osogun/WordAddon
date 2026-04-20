"""Embedding service abstraction.

Purpose:
- Encapsulates embedding creation for text chunks.
- Keeps compatibility with OpenAI-compatible APIs.
"""
from __future__ import annotations

import hashlib


class EmbeddingService:
    """Simple deterministic mock embedding service for template use.

    TODO: Replace with real embedding call to OpenAI-compatible endpoint.
    """

    def embed(self, text: str) -> list[float]:
        """Return a small deterministic vector from input text hash."""
        digest = hashlib.sha256(text.encode("utf-8")).digest()
        return [int(byte) / 255 for byte in digest[:16]]
