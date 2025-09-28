from src.config import Settings, make_llm
from src.pipeline.orchestrator import Orchestrator
from src.models import MarketStudyRequest


def test_smoke():
    llm = make_llm(Settings(provider="mock", model_name="mock-1"))
    orch = Orchestrator(llm=llm, cache_dir=__import__("pathlib").Path("artifacts"))
    result = orch.run(MarketStudyRequest(verticals=["Utilities"], region="EU"))
    assert result.report_markdown.strip() != ""
    assert result.metrics and result.insights
