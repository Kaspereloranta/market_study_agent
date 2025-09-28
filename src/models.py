from __future__ import annotations

from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field


class Evidence(BaseModel):
    source: str
    title: str
    snippet: str
    url: Optional[str] = None
    date: Optional[datetime] = None
    tags: List[str] = Field(default_factory=list)
    score: float = 0.0


class MarketMetric(BaseModel):
    vertical: str
    market_size_usd: Optional[float] = None
    cagr_percent: Optional[float] = None
    notes: str = ""
    evidence: List[Evidence] = Field(default_factory=list)


class SegmentProfile(BaseModel):
    vertical: str
    segments: List[str]
    rationale: str


class UseCase(BaseModel):
    vertical: str
    name: str
    description: str
    lorawan_fit: str


class CompetitiveLandscape(BaseModel):
    vertical: str
    providers: List[str]
    notes: str


class ScoringCriteria(BaseModel):
    vertical: str
    adoption_readiness: int
    strategic_fit: int
    competition_intensity: int
    regulatory_risk: int
    overall_score: float
    notes: str


class FinancialProjection(BaseModel):
    vertical: str
    tam_usd: Optional[float]
    sam_usd: Optional[float]
    som_usd: Optional[float]
    year1_revenue_usd: Optional[float]
    payback_months: Optional[int]
    sensitivity_notes: str


class KnowledgeNote(BaseModel):
    title: str
    content: str
    tags: List[str] = Field(default_factory=list)


class Insight(BaseModel):
    vertical: str
    summary: str
    key_points: List[str]
    recommendation: str


class MarketStudyRequest(BaseModel):
    verticals: List[str]
    region: str = "Global"


class MarketStudyResult(BaseModel):
    request: MarketStudyRequest
    metrics: List[MarketMetric]
    segments: List[SegmentProfile]
    use_cases: List[UseCase]
    competition: List[CompetitiveLandscape]
    scoring: List[ScoringCriteria]
    financials: List[FinancialProjection]
    knowledge: List[KnowledgeNote]
    insights: List[Insight]
    report_markdown: str
