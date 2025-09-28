from __future__ import annotations

from dataclasses import dataclass
from typing import Generic, TypeVar

from ..llm.providers import LLMProvider

I = TypeVar("I")
O = TypeVar("O")


@dataclass
class Agent(Generic[I, O]):
    name: str
    llm: LLMProvider

    def run(self, inp: I) -> O:  # pragma: no cover - to be overridden
        raise NotImplementedError
