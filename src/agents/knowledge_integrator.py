from __future__ import annotations

from typing import List

from ..llm.providers import LLMProvider
from ..models import KnowledgeNote


class KnowledgeIntegrator:
    def __init__(self, llm: LLMProvider):
        self.llm = llm

    def run(self, artifacts: List[str]) -> List[KnowledgeNote]:
        content = " | ".join(artifacts)
        note = self.llm.complete(f"Summarize internal references: {content}")
        return [KnowledgeNote(title="Internal knowledge digest", content=note, tags=["internal"])]
