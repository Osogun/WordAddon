"""Environment configuration module.

Purpose:
- Central place for environment variables.
- Prevent hardcoded secrets in application logic.
"""
from pydantic import BaseModel
import os


class Settings(BaseModel):
    """Application settings loaded from environment."""

    openai_api_base: str = os.getenv("OPENAI_API_BASE", "https://api.openai.com/v1")
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    model_name: str = os.getenv("MODEL_NAME", "gpt-4o-mini")


settings = Settings()
