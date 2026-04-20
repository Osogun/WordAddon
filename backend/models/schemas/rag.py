"""Pydantic models for RAG ingestion responses."""
from pydantic import BaseModel


class UploadResponse(BaseModel):
    """Response after uploading and indexing a source document."""

    id: str
    filename: str
    chunks_indexed: int
