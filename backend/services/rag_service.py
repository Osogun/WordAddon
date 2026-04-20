"""RAG service module.

Purpose:
- Own ingestion pipeline: read file -> chunk text -> embed -> store.
- Expose retrieval for AI agent prompt enrichment.
"""
from __future__ import annotations

import uuid
from typing import Iterable

from fastapi import UploadFile

from services.embedding_service import EmbeddingService
from vectorstores.in_memory import InMemoryVectorStore


class RAGService:
    """Coordinates RAG indexing and retrieval workflows."""

    def __init__(self) -> None:
        """Initialize source registry, embedder, and default vector store."""
        self.embedding_service = EmbeddingService()
        self.vector_store = InMemoryVectorStore()
        self._sources: dict[str, dict] = {}

    async def ingest_upload(self, file: UploadFile) -> dict:
        """Ingest uploaded file and return source metadata.

        Supports plain text payloads in this template.
        TODO: Add PDF/DOCX extraction and async job queue for large files.
        """
        raw = await file.read()
        text = raw.decode("utf-8", errors="ignore")

        source_id = str(uuid.uuid4())
        chunks = list(self._chunk_text(text, chunk_size=500, overlap=100))

        for idx, chunk in enumerate(chunks):
            vector = self.embedding_service.embed(chunk)
            self.vector_store.add(
                item_id=f"{source_id}-{idx}",
                vector=vector,
                metadata={"source_id": source_id, "filename": file.filename, "chunk_index": idx},
                text=chunk,
            )

        self._sources[source_id] = {"id": source_id, "filename": file.filename or "unknown"}
        return {"id": source_id, "filename": file.filename or "unknown", "chunks_indexed": len(chunks)}

    def retrieve(self, query: str, top_k: int) -> list[str]:
        """Retrieve top_k relevant text chunks for query."""
        query_vector = self.embedding_service.embed(query)
        hits = self.vector_store.query(query_vector, top_k=top_k)
        return [hit["text"] for hit in hits]

    def list_sources(self) -> list[dict]:
        """Return source metadata list for UI."""
        return list(self._sources.values())

    def delete_source(self, source_id: str) -> bool:
        """Delete source metadata and associated vectors."""
        if source_id not in self._sources:
            return False
        self.vector_store.delete_by_source(source_id)
        self._sources.pop(source_id, None)
        return True

    @staticmethod
    def _chunk_text(text: str, chunk_size: int, overlap: int) -> Iterable[str]:
        """Yield overlapping chunks for retrieval-friendly indexing."""
        start = 0
        while start < len(text):
            end = min(start + chunk_size, len(text))
            yield text[start:end]
            if end == len(text):
                break
            start = max(0, end - overlap)


rag_service = RAGService()
