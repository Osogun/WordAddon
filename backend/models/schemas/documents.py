"""Pydantic models for source management endpoints."""
from pydantic import BaseModel


class SourceItem(BaseModel):
    """Metadata describing an uploaded source file."""

    id: str
    filename: str


class ListSourcesResponse(BaseModel):
    """Collection response for source listing."""

    items: list[SourceItem]


class DeleteSourceResponse(BaseModel):
    """Response from source delete endpoint."""

    success: bool
