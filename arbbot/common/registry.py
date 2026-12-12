"""Run registry: every research run gets its own immutable directory under results/<strategy>/.

One directory per run, results/<strategy>/<run_id>/, found through its manifest. Existing run directories are never overwritten.
"""
from __future__ import annotations

import json
import subprocess
import uuid
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

RESULTS = Path("results")


def _git_sha() -> str:
    try:
        return subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        return "unknown"


def to_jsonable(o):
    if isinstance(o, dict):
        return {str(k): to_jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [to_jsonable(v) for v in o]
    if isinstance(o, (np.floating, float)):
        f = float(o)
        return None if not np.isfinite(f) else f
    if isinstance(o, np.integer):
        return int(o)
    if isinstance(o, np.bool_):
        return bool(o)
    if isinstance(o, (pd.Timestamp,)):
        return str(o.date())
    if hasattr(o, "model_dump"):
        return to_jsonable(o.model_dump(mode="json"))
    return o


def write_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(to_jsonable(obj), indent=1))


class Run:
    def __init__(self, strategy: str, version: str, root: Path = RESULTS):
        ts = datetime.now(timezone.utc)
        self.id = f"{ts:%Y%m%dT%H%M%SZ}-{uuid.uuid4().hex[:6]}"
        self.strategy = strategy
        self.root = root
        self.dir = root / strategy / self.id
        if self.dir.exists():
            raise FileExistsError(self.dir)
        self.dir.mkdir(parents=True)
        self.manifest = {"run_id": self.id, "strategy": strategy, "strategy_version": version,
                         "code_version": _git_sha(), "started_at": ts.isoformat(timespec="seconds"),
                         "status": "running", "results_location": str(self.dir), "errors": []}
        self.save_manifest()

    def save_manifest(self):
        write_json(self.dir / "manifest.json", self.manifest)

    def write(self, name: str, obj) -> Path:
        p = self.dir / name
        write_json(p, obj)
        return p

    def finish(self, status: str, **extra):
        self.manifest.update(extra)
        self.manifest["status"] = status
        self.manifest["finished_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
        self.save_manifest()


SUMMARY_KEYS = ("run_id", "strategy", "strategy_version", "code_version", "started_at", "finished_at",
                "status", "results_location", "data_period", "classification", "headline")


def list_runs(root: Path = RESULTS) -> list[dict]:
    """All runs, oldest first, read from each run's own manifest.

    No shared index file: every committed result file belongs to exactly one run, so results
    from concurrent workflow runs never conflict when pushed.
    """
    runs = []
    for m in root.glob("*/*/manifest.json"):
        d = json.loads(m.read_text())
        runs.append({k: d.get(k) for k in SUMMARY_KEYS} | {"results_location": str(m.parent)})
    return sorted(runs, key=lambda r: (r["started_at"] or "", r["run_id"]))


def latest(strategy: str, root: Path = RESULTS, status: str = "completed") -> dict | None:
    runs = [r for r in list_runs(root) if r["strategy"] == strategy and r["status"] == status]
    return runs[-1] if runs else None
