from __future__ import annotations

import hashlib
from abc import ABC, abstractmethod


class LLMProvider(ABC):
    @abstractmethod
    def complete(self, prompt: str, *, system: str | None = None) -> str:  # pragma: no cover - interface
        raise NotImplementedError


class MockProvider(LLMProvider):
    """Deterministic mock for offline/dev usage."""

    def __init__(self, model: str = "mock-1") -> None:
        self.model = model

    def complete(self, prompt: str, *, system: str | None = None) -> str:
        key = (system or "") + "\n" + prompt
        digest = hashlib.sha1(key.encode("utf-8")).hexdigest()[:8]
        # Return a short synthetic summary
        lines = [l.strip() for l in prompt.splitlines() if l.strip()]
        snippet = (" ".join(lines))[:240]
        return f"[mock:{self.model}:{digest}] {snippet}"


class OpenAIProvider(LLMProvider):
    def __init__(self, api_key: str, model: str) -> None:
        self.api_key = api_key
        self.model = model

    def complete(self, prompt: str, *, system: str | None = None) -> str:
        raise RuntimeError("OpenAIProvider not implemented in offline template. Set LLM_PROVIDER=mock for dev.")


class AzureOpenAIProvider(LLMProvider):
    def __init__(self, endpoint: str, api_key: str, model: str) -> None:
        self.endpoint = endpoint
        self.api_key = api_key
        self.model = model

    def complete(self, prompt: str, *, system: str | None = None) -> str:
        raise RuntimeError("AzureOpenAIProvider not implemented in offline template. Set LLM_PROVIDER=mock for dev.")
