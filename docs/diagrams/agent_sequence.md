# Agent Orchestration Sequence

```mermaid
sequenceDiagram
    autonumber
    participant User
    participant CLI as CLI (Typer)
    participant O as Orchestrator
    participant MS as Market Scout
    participant DS as Data Steward
    participant SP as Segment Profiler
    participant UCM as Use Case Miner
    participant CE as Criteria Evaluator
    participant CA as Competitive Analyst
    participant FM as Financial Modeler
    participant KI as Knowledge Integrator
    participant IS as Insight Synthesizer
    participant RG as Report Generator

    User->>CLI: python -m src --vertical ...
    CLI->>O: MarketStudyRequest

    O->>MS: run(verticals, region)
    MS-->>O: MarketMetric[] (+Evidence[])
    O->>DS: persist_evidence()
    DS-->>O: artifact paths

    O->>SP: run(verticals, region)
    SP-->>O: SegmentProfile[]

    O->>UCM: run(verticals)
    UCM-->>O: UseCase[]

    par Evaluation
      O->>CE: run(verticals)
      CE-->>O: ScoringCriteria[]
      O->>CA: run(verticals)
      CA-->>O: CompetitiveLandscape[]
      O->>FM: run(verticals)
      FM-->>O: FinancialProjection[]
    end

    O->>KI: run(artifacts)
    KI-->>O: KnowledgeNote[]

    O->>IS: run(metrics, scoring)
    IS-->>O: Insight[]

    O->>RG: render_markdown(result)
    RG-->>O: report.md

    O-->>CLI: MarketStudyResult + files
    CLI-->>User: Paths to markdown + json
```