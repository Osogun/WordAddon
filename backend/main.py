"""Main FastAPI application entrypoint.

Purpose:
- Creates app instance.
- Registers route modules.
- Exposes a simple health endpoint for local verification.
"""
from fastapi import FastAPI

from routes.chat import router as chat_router
from routes.rag import router as rag_router
from routes.documents import router as documents_router

app = FastAPI(title="AI Word Add-in Template API")

app.include_router(chat_router)
app.include_router(rag_router)
app.include_router(documents_router)


@app.get("/health")
def health() -> dict:
    """Return simple liveness payload."""
    return {"status": "ok"}
