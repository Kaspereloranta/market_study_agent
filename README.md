# Market Study Agent (IoT Service Expansion)

An agentic AI pipeline that runs a structured market study for an IoT service infrastructure provider exploring new verticals. It implements the agents from your design and adds a few missing roles (Data Steward, Report Generator, Orchestrator).

## What you get
- Modular agents with typed inputs/outputs
- Orchestration that supports sequential and parallel phases
- Pluggable LLM provider abstraction (set via env)
- Data cache and evidence ledger
- CLI to run full study and export a Markdown/Excel report
- Minimal tests and static checks

## Quick start (Windows PowerShell)
1. Create a virtual environment and install:

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install -U pip; pip install -e .[dev]
```

2. Configure environment variables in `.env`:

```
LLM_PROVIDER=openai          # or azure_openai, or mock
OPENAI_API_KEY=sk-...        # if LLM_PROVIDER=openai
AZURE_OPENAI_ENDPOINT=...    # if LLM_PROVIDER=azure_openai
AZURE_OPENAI_API_KEY=...
MODEL_NAME=gpt-4o-mini       # or other
```

3. Run a sample study (two equivalent ways):

```powershell
# Module entrypoint (comma-separated string)
python -m src --verticals "Smart Buildings, Agriculture, Utilities" --region "EU" --out reports/sample_study.md

# Module entrypoint (repeatable flags — avoids quoting issues in PowerShell)
python -m src --vertical Smart Buildings --vertical Agriculture --vertical Utilities --region "EU" --out reports/sample_study.md

# Or console script (after `pip install -e .`)
market-study-agent --vertical Smart Buildings --vertical Agriculture --vertical Utilities --region "EU" --out reports/sample_study.md
```

4. Optional: run checks

```powershell
ruff check src; mypy src; pytest -q
```

## Architecture
- MarketScout → SegmentProfiler → UseCaseMiner
- CriteriaEvaluator → CompetitiveAnalyst → FinancialModeler
- KnowledgeIntegrator aggregates internal evidence
- InsightSynthesizer composes findings
- DataSteward persists sources and citations
- ReportGenerator produces Markdown and Excel outputs
- Orchestrator coordinates phases and dependencies

See `src/agents/` and `src/pipeline/` for details.

### Diagrams
- Info flow: `docs/diagrams/agent_flow.md` (Mermaid)
- Sequence: `docs/diagrams/agent_sequence.md` (Mermaid)

## Notes
- Network calls are minimal by default. Replace placeholder web fetching with your data sources.
- The mock LLM provider allows running without keys for development.
