"""AI agent orchestration module.

Purpose:
- Build prompts with user query + Word context + RAG chunks.
- Provide a clean class boundary for swapping model provider logic.
"""
from __future__ import annotations

from services.rag_service import rag_service


class AIAgent:
    """Template AI agent for writing-assistant tasks."""

    def respond(self, user_query: str, document_context: str, use_rag: bool, top_k: int) -> str:
        """Generate assistant response.

        TODO: Replace mock response with real OpenAI-compatible chat completion call.
        """
        rag_chunks = self.rag_retriever(user_query, top_k) if use_rag else []
        prompt = self.prompt_builder(user_query, document_context, rag_chunks)

        # Mock output for template clarity.
        return (
            "[TEMPLATE RESPONSE] This is where the model output goes.\n\n"
            f"Prompt preview:\n{prompt[:600]}"
        )

    def prompt_builder(self, user_query: str, document_context: str, rag_chunks: list[str]) -> str:
        """Construct structured prompt for LLM."""
        context_block = self.context_loader(document_context)
        rag_block = "\n\n".join(f"- {chunk}" for chunk in rag_chunks) or "(No external knowledge retrieved)"

        return (
            "You are an AI writing assistant for Microsoft Word.\n"
            "Help with writing, editing, proofreading, summarizing, rewriting, and quality evaluation.\n\n"
            f"User Query:\n{user_query}\n\n"
            f"Document Context:\n{context_block}\n\n"
            f"Retrieved Knowledge:\n{rag_block}\n\n"
            "Instructions:\n"
            "1) Be concise and practical.\n"
            "2) If rewriting, provide improved text directly.\n"
            "3) If evaluating quality, include strengths and improvements.\n"
        )

    def context_loader(self, document_context: str) -> str:
        """Normalize and trim document context sent by add-in."""
        cleaned = (document_context or "").strip()
        return cleaned if cleaned else "(No document text provided by add-in)"

    def rag_retriever(self, query: str, top_k: int) -> list[str]:
        """Fetch relevant chunks from RAG service."""
        return rag_service.retrieve(query=query, top_k=top_k)
