"""Chat route module.

Purpose:
- Accept user chat requests from add-in.
- Delegate business logic to AI agent service.
"""
from fastapi import APIRouter

from models.schemas.chat import ChatRequest, ChatResponse
from services.ai_agent import AIAgent

router = APIRouter(tags=["chat"])
agent = AIAgent()


@router.post("/chat", response_model=ChatResponse)
def chat(payload: ChatRequest) -> ChatResponse:
    """Handle chat request and return assistant answer."""
    answer = agent.respond(
        user_query=payload.message,
        document_context=payload.document_context,
        use_rag=payload.use_rag,
        top_k=payload.top_k,
    )
    return ChatResponse(answer=answer)
