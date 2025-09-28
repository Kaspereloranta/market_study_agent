from __future__ import annotations

from typing import List

from ..llm.providers import LLMProvider
from ..models import ScoringCriteria


class CriteriaEvaluator:
    def __init__(self, llm: LLMProvider):
        self.llm = llm

    def run(self, verticals: List[str]) -> List[ScoringCriteria]:
        out: List[ScoringCriteria] = []
        for v in verticals:
            # Deterministic mock scores on 1-10 scale
            ar = 6 + (abs(hash(v)) % 4)           # adoption readiness (higher better)
            sf = 6 + (abs(hash("sf" + v)) % 4)    # strategic fit (higher better)
            ci = 4 + (abs(hash("ci" + v)) % 5)    # competition intensity (lower better)
            rr = 3 + (abs(hash("rr" + v)) % 5)    # regulatory risk (lower better)

            # Weighted index 0-10: positives 0.6, negatives 0.4
            positive = 0.3 * ar + 0.3 * sf
            negative = 0.2 * (10 - ci) + 0.2 * (10 - rr)
            overall_raw = positive + negative  # already roughly 0..10
            overall = round(max(0.0, min(10.0, overall_raw)), 1)
            notes = self.llm.complete(f"Explain scoring for {v} over adoption, fit, competition, regulation.")
            out.append(
                ScoringCriteria(
                    vertical=v,
                    adoption_readiness=ar,
                    strategic_fit=sf,
                    competition_intensity=ci,
                    regulatory_risk=rr,
                    overall_score=overall,
                    notes=notes,
                )
            )
        return out
