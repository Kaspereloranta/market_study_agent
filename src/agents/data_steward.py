from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable

from ..models import Evidence


class DataSteward:
    def __init__(self, base_dir: Path) -> None:
        self.base_dir = base_dir
        self.base_dir.mkdir(parents=True, exist_ok=True)

    def persist_evidence(self, vertical: str, evidence: Iterable[Evidence]) -> Path:
        path = self.base_dir / f"{vertical.replace(' ', '_').lower()}_evidence.json"
        data = [e.model_dump() for e in evidence]
        path.write_text(json.dumps(data, indent=2, default=str), encoding="utf-8")
        return path
