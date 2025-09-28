from __future__ import annotations

from typing import List

from ..llm.providers import LLMProvider
from ..models import SegmentProfile


class SegmentProfiler:
    def __init__(self, llm: LLMProvider):
        self.llm = llm

    def run(self, verticals: List[str], region: str) -> List[SegmentProfile]:
        out: List[SegmentProfile] = []
        for v in verticals:
            rationale = self.llm.complete(
                f"Cluster customer segments for {v} in {region} by adoption readiness, geography, and size."
            )
            out.append(
                SegmentProfile(
                    vertical=v,
                    segments=["Early adopters", "Mid-market", "Enterprise"],
                    rationale=rationale,
                )
            )
        return out
