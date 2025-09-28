from __future__ import annotations

from typing import List

from ..llm.providers import LLMProvider
from ..models import UseCase


class UseCaseMiner:
    def __init__(self, llm: LLMProvider):
        self.llm = llm

    def run(self, verticals: List[str]) -> List[UseCase]:
        out: List[UseCase] = []
        for v in verticals:
            for name in ["Asset tracking", "Remote monitoring", "Predictive maintenance"]:
                desc = self.llm.complete(f"Describe the IoT use case '{name}' for {v}.")
                out.append(UseCase(vertical=v, name=name, description=desc, lorawan_fit="High"))
        return out
