from __future__ import annotations

from pathlib import Path
from typing import List

from ..agents.competitive_analyst import CompetitiveAnalyst
from ..agents.criteria_evaluator import CriteriaEvaluator
from ..agents.data_steward import DataSteward
from ..agents.financial_modeler import FinancialModeler
from ..agents.insight_synthesizer import InsightSynthesizer
from ..agents.knowledge_integrator import KnowledgeIntegrator
from ..agents.market_scout import MarketScout
from ..agents.segment_profiler import SegmentProfiler
from ..agents.use_case_miner import UseCaseMiner
from ..llm.providers import LLMProvider
from ..models import MarketStudyRequest, MarketStudyResult
from ..reporting.generator import render_markdown


class Orchestrator:
    def __init__(self, llm: LLMProvider, cache_dir: Path) -> None:
        self.llm = llm
        self.cache_dir = cache_dir
        self.cache_dir.mkdir(parents=True, exist_ok=True)

    def run(self, request: MarketStudyRequest) -> MarketStudyResult:
        # Sequential start: scouting feeds profiler and use-case miner
        scout = MarketScout(self.llm)
        metrics = scout.run(request.verticals, request.region)

        steward = DataSteward(self.cache_dir)
        for m in metrics:
            steward.persist_evidence(m.vertical, m.evidence)

        profiler = SegmentProfiler(self.llm)
        segments = profiler.run(request.verticals, request.region)

        miner = UseCaseMiner(self.llm)
        use_cases = miner.run(request.verticals)

        # Parallel evaluation (conceptually): criteria & competition & financials
        evaluator = CriteriaEvaluator(self.llm)
        scoring = evaluator.run(request.verticals)

        comp = CompetitiveAnalyst(self.llm)
        competition = comp.run(request.verticals)

        fin = FinancialModeler(self.llm)
        financials = fin.run(request.verticals)

        # Knowledge integration (placeholder)
        ki = KnowledgeIntegrator(self.llm)
        knowledge = ki.run(["internal_wiki", "past_RFPs"])

        # Synthesis
        synth = InsightSynthesizer(self.llm)
        insights = synth.run(metrics, scoring)

        result = MarketStudyResult(
            request=request,
            metrics=metrics,
            segments=segments,
            use_cases=use_cases,
            competition=competition,
            scoring=scoring,
            financials=financials,
            knowledge=knowledge,
            insights=insights,
            report_markdown="",
        )
        result.report_markdown = render_markdown(result)
        return result
