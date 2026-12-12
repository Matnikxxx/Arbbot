"""End-to-end research runs on SYNTHETIC data: every artefact is written, test is touched once per run."""
import json

import synth

from arbbot.pairs import research as pairs_research
from arbbot.pairs.config import PairsConfig
from arbbot.statarb import research as statarb_research
from arbbot.statarb.config import StatArbConfig


def _check(run, strategy, tmp_path):
    d = tmp_path / "results" / strategy / run.id
    assert run.manifest["status"] == "completed", run.manifest.get("errors")
    s = json.loads((d / "summary.json").read_text())
    assert set(s["phases"]) >= {"train", "validation", "test"}
    assert s["classification"]["classification"] and s["classification"]["reasons"]
    assert set(s["cost_sensitivity"]) == {"optimistic", "base", "conservative", "zero"}
    assert (d / "report.md").exists() and (d / "trials.json").exists()
    log = [json.loads(f.read_text()) for f in (tmp_path / "results" / strategy / "test_access").glob("*.json")]
    # Selected config plus any alternative model evaluated on test; all logged against this run.
    assert log and all(e["run_id"] == run.id for e in log)
    return s


def test_pairs_research_end_to_end(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    cfg = PairsConfig.model_validate({"search": {"entry_z": [1.5, 2.0]}, "experimental": {}})
    run = pairs_research.run(synth.research_config(), cfg, data=synth.dataset())
    s = _check(run, "pairs", tmp_path)
    assert s["n_trials"] == 2


def test_statarb_research_end_to_end(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    cfg = StatArbConfig.model_validate({"params": {"rebalance_days": 5}, "search": {"n_factors": [3]}, "experimental": {}})
    run = statarb_research.run(synth.research_config(), cfg, data=synth.dataset(n_sectors=4, per_sector=6))
    _check(run, "statarb", tmp_path)


def test_development_run_never_touches_test(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    cfg = StatArbConfig.model_validate({"params": {"rebalance_days": 5}, "search": {"n_factors": [3]}, "experimental": {}})
    run = statarb_research.run(synth.research_config(evaluate_test=False), cfg, data=synth.dataset(n_sectors=4, per_sector=6))
    assert run.manifest["status"] == "completed", run.manifest.get("errors")
    s = json.loads((tmp_path / "results" / "statarb" / run.id / "summary.json").read_text())
    assert set(s["phases"]) == {"train", "validation"} and s["cost_sensitivity"] == {} and s["test_access"] is None
    assert all(set(v) <= {"validation"} for v in s["experimental"].values())
    assert not (tmp_path / "results" / "statarb" / "test_access").exists()
    assert s["classification"]["classification"] in ("Rejected", "Requires further research")
