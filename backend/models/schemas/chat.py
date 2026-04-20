"""Pydantic chat request/response models."""
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """Inbound payload for chat endpoint."""

    message: str = Field(..., description="User chat message.")
    document_context: str = Field(default="", description="Current Word document or selected text.")
    use_rag: bool = Field(default=True, description="Whether retrieval should be used.")
    top_k: int = Field(default=3, ge=1, le=10, description="Number of retrieved chunks.")


class ChatResponse(BaseModel):
    """Outbound chat response payload."""

    answer: str
