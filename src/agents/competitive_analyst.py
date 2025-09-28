from __future__ import annotations

from typing import List

from ..llm.providers import LLMProvider
from ..models import CompetitiveLandscape


class CompetitiveAnalyst:
    def __init__(self, llm: LLMProvider):
        self.llm = llm

    def run(self, verticals: List[str]) -> List[CompetitiveLandscape]:
        out: List[CompetitiveLandscape] = []
        for v in verticals:
            notes = self.llm.complete(f"List top IoT providers and gaps for vertical {v}.")
            out.append(
                CompetitiveLandscape(
                    vertical=v,
                    providers=["Provider A", "Provider B", "Provider C"],
                    notes=notes,
                )
            )
        return out
