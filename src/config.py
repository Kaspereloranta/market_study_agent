from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Literal

from dotenv import load_dotenv

from .llm.providers import AzureOpenAIProvider, LLMProvider, MockProvider, OpenAIProvider


@dataclass
class Settings:
    provider: Literal["mock", "openai", "azure_openai"] = "mock"
    model_name: str = "mock-1"
    openai_api_key: str | None = None
    azure_endpoint: str | None = None
    azure_api_key: str | None = None


def load_settings() -> Settings:
    load_dotenv(override=False)
    return Settings(
        provider=os.getenv("LLM_PROVIDER", "mock").lower(),
        model_name=os.getenv("MODEL_NAME", "mock-1"),
        openai_api_key=os.getenv("OPENAI_API_KEY"),
        azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        azure_api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    )


def make_llm(settings: Settings) -> LLMProvider:
    if settings.provider == "mock":
        return MockProvider(model=settings.model_name)
    if settings.provider == "openai":
        if not settings.openai_api_key:
            raise RuntimeError("OPENAI_API_KEY is required for LLM_PROVIDER=openai")
        return OpenAIProvider(api_key=settings.openai_api_key, model=settings.model_name)
    if settings.provider == "azure_openai":
        if not (settings.azure_endpoint and settings.azure_api_key):
            raise RuntimeError("AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY required for azure_openai")
        return AzureOpenAIProvider(endpoint=settings.azure_endpoint, api_key=settings.azure_api_key, model=settings.model_name)
    raise ValueError(f"Unknown provider: {settings.provider}")
