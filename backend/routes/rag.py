"""RAG ingestion routes.

Purpose:
- Accept document uploads.
- Trigger chunk + embedding + indexing pipeline.
"""
from fastapi import APIRouter, UploadFile, File

from models.schemas.rag import UploadResponse
from services.rag_service import rag_service

router = APIRouter(prefix="/rag", tags=["rag"])


@router.post("/upload", response_model=UploadResponse)
async def upload(file: UploadFile = File(...)) -> UploadResponse:
    """Upload a source file and index it in vector store."""
    source = await rag_service.ingest_upload(file)
    return UploadResponse(id=source["id"], filename=source["filename"], chunks_indexed=source["chunks_indexed"])
