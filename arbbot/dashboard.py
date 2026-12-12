"""Build the static dashboard data from persisted results (results/ -> site/data/).

Outputs:
- site/data/index.json, site/data/runs/<run_id>.json, site/data/schema.json (derived, not committed; served by GitHub Pages)
- dist/arbbot-dashboard.html: one self-contained file with the data embedded, for offline viewing
  (e.g. downloaded from a workflow artifact) when Pages is not available for a private repository.
Only research results are published: no keys, no raw vendor price files.
"""
from __future__ import annotations

import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

from arbbot.common.config import ResearchConfig
from arbbot.common.registry import RESULTS, list_runs
from arbbot.pairs.config import PairsConfig
from arbbot.statarb.config import StatArbConfig

SITE = Path("site")
DIST = Path("dist")


def schemas() -> dict:
    return {"research": ResearchConfig.model_json_schema(), "pairs": PairsConfig.model_json_schema(),
            "statarb": StatArbConfig.model_json_schema(),
            "defaults": {"research": json.loads(ResearchConfig().model_dump_json()),
                         "pairs": json.loads(PairsConfig().model_dump_json()),
                         "statarb": json.loads(StatArbConfig().model_dump_json())}}


def _read(p: Path):
    return json.loads(p.read_text()) if p.exists() else None


def _run_payload(entry: dict) -> dict:
    d = Path(entry["results_location"])
    out = {"manifest": _read(d / "manifest.json") or entry, "summary": _read(d / "summary.json")}
    tr = _read(d / "trials.json")
    if tr:
        out["trials"] = {k: tr[k] for k in ("trials", "selected_index", "selected_overrides", "sensitivity", "invalid") if k in tr}
    pt = _read(d / "pairs_table.json")
    if pt is not None:
        out["pairs_table"] = pt
    for name in ("plan.json", "download_status.json", "alpaca_validation.json", "quality.json"):
        v = _read(d / name)
        if v is not None:
            out[name.replace(".json", "")] = v
    rep = d / "report.md"
    if rep.exists():
        out["report_md"] = rep.read_text()
    return out


def build(root: Path = RESULTS, site: Path = SITE, dist: Path = DIST) -> dict:
    runs = list_runs(root)
    data_dir = site / "data" / "runs"
    if data_dir.exists():
        shutil.rmtree(data_dir)
    data_dir.mkdir(parents=True)
    payloads = {}
    for e in runs:
        if not Path(e["results_location"]).exists():
            continue
        payloads[e["run_id"]] = p = _run_payload(e)
        (data_dir / f"{e['run_id']}.json").write_text(json.dumps(p))
    latest = {}
    for e in runs:
        if e["status"] in ("completed", "partial"):
            latest[e["strategy"]] = e["run_id"]
    pairs_runs = [p["summary"] for p in payloads.values() if p["manifest"].get("strategy") == "pairs" and p.get("summary")]
    sa_runs = [p["summary"] for p in payloads.values() if p["manifest"].get("strategy") == "statarb" and p.get("summary")]
    lp = payloads.get(latest.get("pairs"), {}).get("summary") or {}
    funnel = {}
    for ph in lp.get("phases", {}).values():
        for w in ph.get("funnel", []):
            for k, v in w.items():
                if k != "formation_end":
                    funnel[k] = funnel.get(k, 0) + v
    classes = [s["classification"]["classification"] for s in (lp, payloads.get(latest.get("statarb"), {}).get("summary") or {}) if s]
    ld = payloads.get(latest.get("data"), {})
    overview = {
        "total_runs": len(runs), "pairs_runs": len(pairs_runs), "statarb_runs": len(sa_runs),
        "pairs_tested": sum(s.get("pairs_tested_total", 0) for s in pairs_runs),
        "statarb_models_tested": sum(s.get("n_trials", 0) for s in sa_runs),
        "candidates_discovered_latest": funnel.get("passed_coint"), "candidates_passing_screening_latest": funnel.get("passed_filters"),
        "pairs_selected_latest": funnel.get("selected"),
        "promising": classes.count("Promising"), "rejected": sum(c in ("Rejected", "Not economically viable") for c in classes),
        "latest_run": runs[-1] if runs else None,
        "data_coverage": ld.get("manifest", {}).get("data_period"), "data_headline": ld.get("manifest", {}).get("headline"),
        "api_usage": (ld.get("download_status") or {}).get("vendor_usage_after"),
        "status": {s: next((e["status"] for e in reversed(runs) if e["strategy"] == s), None) for s in ("data", "pairs", "statarb", "comparison")},
        "last_successful_update": next((e.get("finished_at") for e in reversed(runs) if e["status"] == "completed"), None),
    }
    index = {"generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "runs": runs, "latest": latest, "overview": overview}
    (site / "data").mkdir(parents=True, exist_ok=True)
    (site / "data" / "index.json").write_text(json.dumps(index))
    sch = schemas()
    (site / "data" / "schema.json").write_text(json.dumps(sch))
    # Self-contained offline copy.
    dist.mkdir(exist_ok=True)
    html = (site / "index.html").read_text()
    blob = json.dumps({"index": index, "runs": payloads, "schema": sch}).replace("</", "<\\/")
    html = html.replace('<script src="app.js"></script>',
                        f"<script>window.ARBBOT_DATA={blob};</script>\n<style>{(site / 'style.css').read_text()}</style>\n"
                        f"<script>{(site / 'app.js').read_text()}</script>")
    (dist / "arbbot-dashboard.html").write_text(html)
    return {"runs": len(runs), "latest": latest, "site": str(site), "standalone": str(dist / "arbbot-dashboard.html")}
