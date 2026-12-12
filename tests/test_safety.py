"""Safety and structure: strategy independence, no trading paths, dispatch-only workflows, no secrets published."""
import ast
import json
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]


def _imports(pkg: str) -> set[str]:
    out = set()
    for f in (ROOT / "arbbot" / pkg).rglob("*.py"):
        for node in ast.walk(ast.parse(f.read_text())):
            if isinstance(node, ast.ImportFrom) and node.module:
                out.add(node.module)
            elif isinstance(node, ast.Import):
                out |= {a.name for a in node.names}
    return out


@pytest.mark.parametrize("pkg,other", [("pairs", "statarb"), ("statarb", "pairs")])
def test_strategies_are_independent(pkg, other):
    bad = {m for m in _imports(pkg) if m.startswith(f"arbbot.{other}")}
    assert not bad, f"arbbot.{pkg} imports {bad}"


def test_shared_code_does_not_depend_on_a_strategy():
    for m in _imports("common"):
        assert not m.startswith(("arbbot.pairs", "arbbot.statarb")), m


def test_no_order_or_trading_endpoints_in_code():
    forbidden = ("api.alpaca.markets", "paper-api.alpaca.markets", "/v2/orders", "/v2/positions", "submit_order",
                 "place_order", "TradingClient")
    for f in (ROOT / "arbbot").rglob("*.py"):
        text = f.read_text()
        for s in forbidden:
            assert s not in text, f"{s} in {f}"
    from arbbot import alpaca_data
    assert alpaca_data.DATA_BASE.startswith("https://data.alpaca.markets/")
    assert not [n for n in dir(alpaca_data) if "order" in n.lower() or "account" in n.lower()]


def _workflows():
    return sorted((ROOT / ".github" / "workflows").glob("*.yml"))


def test_workflows_are_manual_or_ci_only_and_never_scheduled():
    for f in _workflows():
        wf = yaml.safe_load(f.read_text())
        triggers = wf.get("on", wf.get(True))
        names = set(triggers) if isinstance(triggers, dict) else set([triggers] if isinstance(triggers, str) else triggers)
        assert "schedule" not in names, f
        if f.name == "ci.yml":
            assert names <= {"push", "pull_request"}
        else:
            assert names == {"workflow_dispatch"}, f"{f.name}: {names}"


def test_workflows_pass_secrets_and_inputs_through_env_only():
    for f in list(_workflows()) + list((ROOT / ".github" / "actions").rglob("*.yml")):
        for d in _walk(yaml.safe_load(f.read_text())):
            run = d.get("run")
            if isinstance(run, str):
                assert "secrets." not in run and "inputs." not in run, f"{f.name}: interpolation in run: {run[:80]}"


def _walk(o):
    if isinstance(o, dict):
        yield o
        for v in o.values():
            yield from _walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from _walk(v)


def test_no_secrets_or_raw_data_tracked():
    gi = (ROOT / ".gitignore").read_text().split()
    assert "/data/" in gi and ".env" in gi and ".env.*" in gi


def test_dashboard_build_publishes_results_without_secrets(tmp_path, monkeypatch):
    monkeypatch.setenv("TWELVE_DATA_API_KEY", "SUPERSECRETKEY")
    from arbbot import dashboard
    from arbbot.common.registry import Run
    monkeypatch.chdir(tmp_path)
    res = tmp_path / "results"
    r = Run("pairs", "1.0.0", root=res)
    r.write("summary.json", {"classification": {"classification": "Rejected", "reasons": ["x"]}, "phases": {}})
    r.finish("completed")
    site = tmp_path / "site"
    site.mkdir()
    for n in ("index.html", "style.css", "app.js"):
        (site / n).write_text((ROOT / "site" / n).read_text())
    out = dashboard.build(res, site, tmp_path / "dist")
    assert out["latest"]["pairs"] == r.id
    html = (tmp_path / "dist" / "arbbot-dashboard.html").read_text()
    assert "window.ARBBOT_DATA" in html and 'src="app.js"' not in html
    for p in list(site.rglob("*.json")) + [tmp_path / "dist" / "arbbot-dashboard.html"]:
        assert "SUPERSECRETKEY" not in p.read_text()
    idx = json.loads((site / "data" / "index.json").read_text())
    assert idx["overview"]["rejected"] == 1
