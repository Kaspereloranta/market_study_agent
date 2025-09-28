from __future__ import annotations

from typing import List

from ..llm.providers import LLMProvider
from ..models import MarketMetric
from ..tools.web import fetch_mock_evidence


class MarketScout:
    def __init__(self, llm: LLMProvider):
        self.llm = llm

    def run(self, verticals: List[str], region: str) -> List[MarketMetric]:
        results: List[MarketMetric] = []
        for v in verticals:
            ev = fetch_mock_evidence([v, "market size", "growth"], region)
            summary = self.llm.complete(
                f"Summarize market size and CAGR for {v} in {region} from evidence: "
                + " | ".join(e.title for e in ev)
            )
            # Use simple heuristics for mock numbers
            base = 1000.0 + (abs(hash(v)) % 5000)
            cagr = 5.0 + (abs(hash(v + region)) % 1000) / 100.0 * 0.01
            results.append(
                MarketMetric(vertical=v, market_size_usd=base * 1e6, cagr_percent=cagr, notes=summary, evidence=ev)
            )
        return results
