from __future__ import annotations

from typing import List

from ..llm.providers import LLMProvider
from ..models import Insight, MarketMetric, ScoringCriteria


class InsightSynthesizer:
    def __init__(self, llm: LLMProvider):
        self.llm = llm

    def run(self, metrics: List[MarketMetric], scoring: List[ScoringCriteria]) -> List[Insight]:
        by_vertical = {m.vertical: {"metric": m} for m in metrics}
        for s in scoring:
            by_vertical.setdefault(s.vertical, {})["score"] = s

        out: List[Insight] = []
        for v, m in by_vertical.items():
            metric: MarketMetric = m.get("metric")  # type: ignore
            score: ScoringCriteria | None = m.get("score")  # type: ignore
            prompt = f"Create a concise recommendation for {v} with market {metric.market_size_usd} and score {getattr(score, 'overall_score', 'n/a')}"
            text = self.llm.complete(prompt)
            out.append(
                Insight(
                    vertical=v,
                    summary=text,
                    key_points=[
                        f"Market size: ${metric.market_size_usd:,.0f}",
                        f"CAGR: {metric.cagr_percent:.1f}%",
                        f"Score: {getattr(score, 'overall_score', 0)}",
                    ],
                    recommendation="Proceed to validation" if (getattr(score, "overall_score", 0) >= 6) else "Monitor",
                )
            )
        return out
