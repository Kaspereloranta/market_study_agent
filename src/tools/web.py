from __future__ import annotations

from datetime import datetime
from typing import Iterable, List

from ..models import Evidence


def fetch_mock_evidence(keywords: Iterable[str], region: str, max_items: int = 5) -> List[Evidence]:
    """Return deterministic mock evidence for offline runs.

    Replace with real connectors (news APIs, search, RFP databases) later.
    """
    kws = ", ".join(sorted({k.lower() for k in keywords}))
    base = f"{kws} in {region}"
    out: List[Evidence] = []
    for i in range(max_items):
        out.append(
            Evidence(
                source="mock-news",
                title=f"Report {i+1} on {base}",
                snippet=f"Summary for {base} (item {i+1}) showing demand signals and IoT LoRaWAN fit.",
                url=f"https://example.com/{i+1}",
                date=datetime(2024, 1, min(28, i + 1)),
                tags=["market", "iot", "lorawan"],
                score=0.5 + i * 0.05,
            )
        )
    return out
