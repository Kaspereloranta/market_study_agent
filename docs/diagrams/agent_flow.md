# Agent Farm Information Flow

This diagram shows the orchestration and information flow among agents in the Market Study Agent system, including the added Data Steward, Report Generator, and Orchestrator.

```mermaid
flowchart TD
    %% Phases
    subgraph P0[User & Control]
      U[User / CLI] --> O[Orchestrator]
    end

    subgraph P1[Scouting]
      MS[Market Scout]\nCollect market size & CAGR + evidence
      DS[Data Steward]\nPersist Evidence JSON by vertical
    end

    subgraph P2[Profiling & Mining]
      SP[Segment Profiler]\nCluster segments
      UCM[Use Case Miner]\nVertical-specific use cases
    end

    subgraph P3[Evaluation (Parallel)]
      CE[Criteria Evaluator]\nScores (0-10 index)
      CA[Competitive Analyst]\nLandscape & gaps
      FM[Financial Modeler]\nTAM/SAM/SOM + Y1 revenue
    end

    subgraph P4[Knowledge]
      KI[Knowledge Integrator]\nInternal notes
    end

    subgraph P5[Synthesis & Reporting]
      IS[Insight Synthesizer]\nRecommendations
      RG[Report Generator]\nMarkdown + JSON
    end

    OUT[(Reports & Artifacts)]

    %% Flow
    O --> MS
    MS -- MarketMetrics + Evidence[] --> DS
    DS -- Evidence paths --> O

    O --> SP
    O --> UCM
    SP -- SegmentProfile[] --> O
    UCM -- UseCase[] --> O

    O --> CE
    O --> CA
    O --> FM
    CE -- ScoringCriteria[] --> O
    CA -- CompetitiveLandscape[] --> O
    FM -- FinancialProjection[] --> O

    O --> KI
    KI -- KnowledgeNote[] --> O

    O --> IS
    IS -- Insight[] --> O

    O --> RG
    RG -- report.md + study.json --> OUT

    %% Styling
    classDef phase fill:#eef5ff,stroke:#4c78a8,stroke-width:1px,color:#123;
    class P0,P1,P2,P3,P4,P5 phase;
```

Key exchanges
- Market Scout → Data Steward: evidence ledger stored per-vertical (JSON).
- Orchestrator gathers outputs from all agents and calls Report Generator.
- Report Generator emits Markdown and a machine-readable JSON.

---

## Data artifacts
- `artifacts/*_evidence.json` — persisted evidence.
- `reports/*.md` — Markdown reports.
- `reports/*.json` — structured results.