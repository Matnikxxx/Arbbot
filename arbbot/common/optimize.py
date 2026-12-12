"""Strategy-neutral parameter search, stability-aware selection and test-set access control.

Selection never sees the test period: the evaluator passed in only runs train and validation
phases. A configuration's score is the median, over itself and its one-step grid neighbours, of
min(train net Sharpe, validation net Sharpe): it prefers stable regions over isolated winners.
"""
from __future__ import annotations

import hashlib
import itertools
import json
import random
from datetime import datetime, timezone
from pathlib import Path

import numpy as np


def config_hash(params: dict) -> str:
    return hashlib.sha1(json.dumps(params, sort_keys=True, default=str).encode()).hexdigest()[:10]


def candidates(search: dict[str, list], mode: str, max_trials: int, seed: int) -> list[dict]:
    keys = sorted(search)
    grid = [dict(zip(keys, v)) for v in itertools.product(*(search[k] for k in keys))]
    if mode == "random" or len(grid) > max_trials:
        rnd = random.Random(seed)
        grid = rnd.sample(grid, min(max_trials, len(grid)))
    return grid


def neighbours(i: int, combos: list[dict], search: dict[str, list]) -> list[int]:
    out = []
    for j, c in enumerate(combos):
        diff = [k for k in search if c[k] != combos[i][k]]
        if len(diff) == 1:
            k = diff[0]
            vals = search[k]
            if abs(vals.index(c[k]) - vals.index(combos[i][k])) == 1:
                out.append(j)
    return out


def select(trials: list[dict], search: dict[str, list], metric: str = "sharpe") -> tuple[int, list[float]]:
    """trials: [{'overrides', 'train': metrics, 'validation': metrics}]. Returns (index, scores)."""
    combos = [t["overrides"] for t in trials]
    base = [min(t["train"].get(metric, -9), t["validation"].get(metric, -9)) for t in trials]
    scores = []
    for i in range(len(trials)):
        group = [base[i]] + [base[j] for j in neighbours(i, combos, search)]
        scores.append(float(np.median(group)))
    return int(np.argmax(scores)), scores


def sensitivity(trials: list[dict], search: dict[str, list], best: int, phase: str = "validation",
                metric: str = "sharpe") -> dict:
    """For each parameter, the metric across its values with all other parameters at the selected values."""
    sel = trials[best]["overrides"]
    out = {}
    for k in search:
        row = {}
        for t in trials:
            o = t["overrides"]
            if all(o[q] == sel[q] for q in search if q != k):
                row[str(o[k])] = t[phase].get(metric)
        out[k] = row
    return out


def record_test_access(strategy: str, params: dict, run_id: str, root: Path = Path("results")) -> dict:
    """Record one test-set evaluation and return how often the test set has been used.

    One file per evaluation under results/<strategy>/test_access/ (committed with results), so
    repeated test use stays visible across runs and concurrent runs never edit the same file.
    """
    d = root / strategy / "test_access"
    d.mkdir(parents=True, exist_ok=True)
    h = config_hash(params)
    n = len(list(d.glob(f"{run_id}-{h}*.json")))
    (d / f"{run_id}-{h}{'-' + str(n) if n else ''}.json").write_text(json.dumps(
        {"run_id": run_id, "config_hash": h, "at": datetime.now(timezone.utc).isoformat(timespec="seconds")}))
    log = [json.loads(f.read_text()) for f in d.glob("*.json")]
    return {"test_evaluations_total": len(log), "distinct_configs_on_test": len({e["config_hash"] for e in log}),
            "this_config_seen_before": sum(e["config_hash"] == h for e in log) > 1}
