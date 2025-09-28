from __future__ import annotations

import json
from pathlib import Path
from typing import List, Optional

import typer
from rich import print

from .config import load_settings, make_llm
from .models import MarketStudyRequest
from .pipeline.orchestrator import Orchestrator

app = typer.Typer(add_completion=False, help="Agentic market study pipeline")


@app.command()
def run(
    verticals: Optional[str] = typer.Option(
        None,
        "--verticals",
        help="Comma-separated verticals e.g. 'Utilities, Agriculture' (PowerShell: put them in one quoted string)",
    ),
    vertical: List[str] = typer.Option(
        [],
        "--vertical",
        help="Repeatable flag for verticals (easier in PowerShell). Example: --vertical Utilities --vertical Agriculture",
    ),
    region: str = typer.Option("Global", help="Geography/region focus"),
    out: Path = typer.Option(Path("reports/report.md"), help="Path to write Markdown report"),
    cache_dir: Path = typer.Option(Path("artifacts"), help="Directory to cache artifacts"),
):
    settings = load_settings()
    llm = make_llm(settings)

    # Build the final vertical list from either --verticals or repeated --vertical flags
    parsed_from_string: List[str] = []
    if verticals:
        parsed_from_string = [v.strip() for v in verticals.split(",") if v.strip()]
    combined = parsed_from_string + vertical
    if not combined:
        raise typer.BadParameter("Provide at least one vertical via --verticals or --vertical")

    request = MarketStudyRequest(verticals=combined, region=region)

    orch = Orchestrator(llm=llm, cache_dir=cache_dir)
    result = orch.run(request)

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(result.report_markdown, encoding="utf-8")

    # Also persist a structured JSON next to the report
    json_path = out.with_suffix(".json")
    json_data = result.model_dump(mode="json")  # ensures datetimes and enums are JSON-ready
    json_path.write_text(json.dumps(json_data, indent=2), encoding="utf-8")

    print(f"[green]Report written to[/green] [bold]{out}[/bold]")
    print(f"[green]Structured JSON written to[/green] [bold]{json_path}[/bold]")


if __name__ == "__main__":
    app()
