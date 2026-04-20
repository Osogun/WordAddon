"""Document source management routes.

Purpose:
- List indexed sources.
- Delete a source and associated chunks.
"""
from fastapi import APIRouter

from models.schemas.documents import ListSourcesResponse, DeleteSourceResponse
from services.rag_service import rag_service

router = APIRouter(tags=["documents"])


@router.get("/documents", response_model=ListSourcesResponse)
def list_documents() -> ListSourcesResponse:
    """Return all uploaded source descriptors."""
    return ListSourcesResponse(items=rag_service.list_sources())


@router.delete("/documents/{source_id}", response_model=DeleteSourceResponse)
def delete_document(source_id: str) -> DeleteSourceResponse:
    """Delete source and vector entries by source_id."""
    deleted = rag_service.delete_source(source_id)
    return DeleteSourceResponse(success=deleted)
