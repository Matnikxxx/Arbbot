"""Side-by-side comparison of the latest completed Pairs and Stat Arb runs.

Reads each strategy's persisted summary; never re-runs or merges strategy logic. Each strategy keeps
its own classification. No winner is forced.
"""
from __future__ import annotations

import json
from pathlib import Path

from arbbot.common import report
from arbbot.common.registry import RESULTS, Run, latest

CRITERIA = [("Train net Sharpe", "train", "net", "sharpe", False), ("Validation net Sharpe", "validation", "net", "sharpe", False),
            ("Test net Sharpe", "test", "net", "sharpe", False), ("Test gross Sharpe", "test", "gross", "sharpe", False),
            ("Test CAGR", "test", "net", "cagr", True), ("Test max drawdown", "test", "net", "max_drawdown", True),
            ("Test Sortino", "test", "net", "sortino", False), ("Test volatility", "test", "net", "volatility", True),
            ("Test daily turnover", "test", "net", "avg_daily_turnover", True), ("Test avg gross exposure", "test", "net", "avg_gross_exposure", True),
            ("Test trading costs ($)", "test", "net", "trading_costs", False), ("Test borrow costs ($)", "test", "net", "borrow_costs", False),
            ("Test trades / episodes", "test", "net", "trades", False)]


def load_summary(entry: dict) -> dict:
    return json.loads((Path(entry["results_location"]) / "summary.json").read_text())


def run(root: Path = RESULTS) -> Run | None:
    sums = {}
    for strat in ("pairs", "statarb"):
        e = latest(strat, root)
        if e:
            sums[strat] = load_summary(e)
    r = Run("comparison", "1.0.0", root)
    rows = []
    for label, ph, kind, key, pct in CRITERIA:
        row = {"criterion": label}
        for strat, s in sums.items():
            row[strat] = s["phases"].get(ph, {}).get(kind, {}).get("metrics", {}).get(key)
        rows.append(row)
    extra = {}
    for strat, s in sums.items():
        cs = s.get("cost_sensitivity", {})
        tr = json.loads((Path(latest(strat, root)["results_location"]) / "trials.json").read_text())
        vals = [t["validation"]["sharpe"] for t in tr["trials"]]
        extra[strat] = {
            "run_id": s["run_id"], "classification": s["classification"],
            "break_even_cost_bps_test": s["phases"].get("test", {}).get("break_even_cost_bps"),
            "conservative_cost_test_sharpe": cs.get("conservative", {}).get("sharpe"),
            "deflated_sharpe_test": s.get("deflated_sharpe_test"), "n_trials": s.get("n_trials"),
            "parameter_robustness": {"validation_sharpe_min": min(vals), "validation_sharpe_median": sorted(vals)[len(vals) // 2],
                                     "validation_sharpe_max": max(vals), "share_positive": sum(v > 0 for v in vals) / len(vals)},
            "regime_test": s["phases"].get("test", {}).get("net", {}).get("by_regime"),
            "capital_requirement_note": "Pairs: gross per pair x pairs held; Stat arb: gross target across the whole universe "
                                        "(more names, smaller positions, more borrow lines).",
        }
    summary = {"run_id": r.id, "strategies": list(sums), "table": rows, "details": extra,
               "note": "Each strategy is classified on its own evidence; this comparison does not pick a winner."}
    r.write("summary.json", summary)
    body = "| Criterion | " + " | ".join(sums) + " |\n|---|" + "---|" * len(sums) + "\n"
    for row, (_, _, _, _, pct) in zip(rows, CRITERIA):
        body += f"| {row['criterion']} | " + " | ".join(report.fmt(row.get(k), pct) for k in sums) + " |\n"
    cls = "\n".join(f"- **{k}**: {v['classification']['classification']}: {' '.join(v['classification']['reasons'])}"
                    for k, v in extra.items())
    rob = "\n".join(f"- {k}: {v['parameter_robustness']}, DSR test {report.fmt(v['deflated_sharpe_test'])}, "
                    f"break-even {report.fmt(v['break_even_cost_bps_test'], nd=1)} bps" for k, v in extra.items())
    report.write_markdown(r.dir / "report.md", [("Classifications (independent)", cls or "No completed runs."),
                                                 ("Metrics", body), ("Robustness", rob), ("Note", summary["note"])],
                          f"Strategy comparison {r.id}")
    r.finish("completed", classification={k: v["classification"]["classification"] for k, v in extra.items()})
    return r
