from __future__ import annotations

from typing import List

from ..llm.providers import LLMProvider
from ..models import FinancialProjection


class FinancialModeler:
    def __init__(self, llm: LLMProvider):
        self.llm = llm

    def run(self, verticals: List[str]) -> List[FinancialProjection]:
        out: List[FinancialProjection] = []
        for v in verticals:
            tam = (100 + (abs(hash("tam" + v)) % 900)) * 1e6
            sam = tam * 0.3
            som = sam * 0.3
            rev1 = som * 0.05
            payback = 12 + (abs(hash("pb" + v)) % 12)
            out.append(
                FinancialProjection(
                    vertical=v,
                    tam_usd=tam,
                    sam_usd=sam,
                    som_usd=som,
                    year1_revenue_usd=rev1,
                    payback_months=payback,
                    sensitivity_notes="Prices +/- 15%, adoption +/- 20%.",
                )
            )
        return out
