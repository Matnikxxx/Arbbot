"""Pairs Trading research run: walk-forward trials on train/validation, stability-aware selection,
one evaluation of the selected configuration on the untouched test period, cost scenarios,
experimental variants, per-pair results and a ranked candidate list (PAIRS_TRADING.md 23-27)."""
from __future__ import annotations

import logging
import math

import numpy as np
import pandas as pd

from arbbot.common import classify, dataset, evaluate, metrics, optimize, report
from arbbot.common.config import CostScenario, ResearchConfig
from arbbot.common.registry import Run, write_json
from arbbot.pairs import VERSION
from arbbot.pairs.config import PairsConfig, PairsParams
from arbbot.pairs.engine import backtest
from arbbot.universe import SURVIVORSHIP_NOTE

log = logging.getLogger(__name__)
ZERO = CostScenario(half_spread_bps=0, slippage_bps=0, impact_bps_at_1pct_adv=0, borrow_bps_annual=0)


def _phase(md, params, cost, rcfg, ph, regime, cache):
    per = getattr(rcfg.periods, ph)
    f = rcfg.universe.filters
    return backtest(md, params, cost, rcfg.initial_capital, per.start, per.end, f.min_price, f.min_dollar_volume,
                    regime=regime if params.regime_filter else None, cache=cache)


def pair_table(results: dict[str, dict], capital: float, params: PairsParams) -> pd.DataFrame:
    """Per-pair statistics across phases. Pair returns are measured on its allocated notional."""
    rows = {}
    notional = params.pair_gross_alloc * capital
    for ph, res in results.items():
        stats_by_pair = {}
        for w in res["windows"]:
            for st in w["selected_stats"]:
                stats_by_pair.setdefault(f"{st['y']}/{st['x']}", []).append(st)
        tr = res["trades"]
        daily = {}
        for k, d in res["pair_daily"].items():
            pk = k.split("#")[0]
            for day, v in d.items():
                daily.setdefault(pk, {}).setdefault(day, 0.0)
                daily[pk][day] += v
        for pk, sts in stats_by_pair.items():
            r = rows.setdefault(pk, {"pair": pk, "y": sts[0]["y"], "x": sts[0]["x"], "sector": sts[0]["sector"],
                                     "industry": sts[0]["industry"]})
            last = sts[-1]
            r[f"{ph}_windows_selected"] = len(sts)
            for key in ("return_corr", "eg_p", "eg_t_yx", "johansen_trace", "johansen_reject", "beta", "half_life",
                        "beta_instability", "spread_sd"):
                r[f"{ph}_{key}"] = last.get(key)
            r[f"{ph}_median_eg_p"] = float(np.median([s["eg_p"] for s in sts]))
            t = tr[tr.pair == pk] if len(tr) else tr
            r[f"{ph}_trades"] = int(len(t))
            if len(t):
                p = t.pnl
                r[f"{ph}_win_rate"] = float((p > 0).mean())
                r[f"{ph}_avg_win"] = float(p[p > 0].mean()) if (p > 0).any() else 0.0
                r[f"{ph}_avg_loss"] = float(p[p <= 0].mean()) if (p <= 0).any() else 0.0
                r[f"{ph}_profit_factor"] = float(p[p > 0].sum() / -p[p <= 0].sum()) if (p <= 0).any() and p[p <= 0].sum() < 0 else None
                r[f"{ph}_avg_holding_days"] = float(t.holding_days.mean())
                r[f"{ph}_gross_pnl"] = float(t.gross_pnl.sum())
                r[f"{ph}_costs"] = float(t.costs.sum())
                r[f"{ph}_net_pnl"] = float(p.sum())
                r[f"{ph}_exit_reasons"] = t.exit_reason.value_counts().to_dict()
            if pk in daily and daily[pk]:
                s = pd.Series(daily[pk]).sort_index()
                eq = notional + s.reindex(res["equity"].index).fillna(0).cumsum()
                m = metrics.performance(eq)
                for key in ("total_return", "cagr", "sharpe", "sortino", "calmar", "max_drawdown"):
                    r[f"{ph}_{key}"] = m.get(key)
                held = (s != 0).reindex(res["equity"].index).fillna(False)
                r[f"{ph}_exposure_days_share"] = float(held.mean())
    df = pd.DataFrame(list(rows.values()))
    if df.empty:
        return df
    # Ranking: persistence of selection, statistical strength, and out-of-sample net result together.
    pers = df.filter(like="_windows_selected").fillna(0).sum(axis=1)
    pval = df.filter(like="_median_eg_p").min(axis=1).fillna(1)
    oos = df.get("test_sharpe", pd.Series(0, index=df.index)).fillna(0)
    consistent = (df.get("validation_net_pnl", pd.Series(0, index=df.index)).fillna(0) > 0) & \
                 (df.get("test_net_pnl", pd.Series(0, index=df.index)).fillna(0) > 0)
    df["rank_score"] = 0.35 * pers.rank(pct=True) + 0.30 * (-pval).rank(pct=True) + 0.25 * oos.rank(pct=True) + 0.10 * consistent
    df["consistent_val_test"] = consistent
    return df.sort_values("rank_score", ascending=False).reset_index(drop=True)


def spread_series(md, pair: str, res: dict, params: PairsParams) -> dict:
    """Spread and z-score of one pair over the windows it traded (for charts), with trade markers."""
    y, x = pair.split("/")
    pieces = []
    for w in res["windows"]:
        for st in w["selected_stats"]:
            if f"{st['y']}/{st['x']}" != pair:
                continue
            lo = md.closes.index.searchsorted(pd.Timestamp(w["formation_end"]))
            hi = min(lo + params.trading_days, len(md.closes) - 1)
            seg = np.log(md.closes[y].iloc[lo - params.zscore_window:hi + 1]) - st["alpha"] - st["beta"] * np.log(md.closes[x].iloc[lo - params.zscore_window:hi + 1])
            z = (seg - seg.rolling(params.zscore_window).mean()) / seg.rolling(params.zscore_window).std()
            pieces.append(pd.DataFrame({"spread": seg, "z": z, "beta": st["beta"]}).iloc[params.zscore_window:])
    if not pieces:
        return {}
    df = pd.concat(pieces)
    df = df[~df.index.duplicated(keep="last")].dropna()
    tr = res["trades"]
    tr = tr[tr.pair == pair] if len(tr) else tr
    return {"dates": [str(d.date()) for d in df.index], "spread": df.spread.round(5).tolist(), "z": df.z.round(3).tolist(),
            "beta": df.beta.round(4).tolist(),
            "trades": tr[["entry_date", "exit_date", "side", "exit_reason", "pnl"]].to_dict("records") if len(tr) else []}


def run(rcfg: ResearchConfig, pcfg: PairsConfig, data: dict | None = None) -> Run:
    run = Run("pairs", VERSION)
    run.write("config.json", {"research": rcfg, "pairs": pcfg})
    try:
        data = data or dataset.load(rcfg)
        md = data["md"]
        per = rcfg.periods
        thr = dataset.regime_thresholds(md, per.train.start, per.train.end)
        regime = metrics.regime_labels(md.market, thr)
        base_cost = rcfg.costs[rcfg.selection_cost_scenario]
        cache: dict = {}
        base = pcfg.params.model_dump()
        trials, invalid = [], []
        for ov in optimize.candidates(pcfg.search, pcfg.search_mode, rcfg.max_trials, rcfg.random_seed):
            try:
                prm = PairsParams(**(base | ov))
            except Exception as e:  # invalid combination (e.g. exit >= entry): recorded, not run
                invalid.append({"overrides": ov, "error": str(e).splitlines()[0]})
                continue
            rec = {"overrides": ov, "hash": optimize.config_hash(prm.model_dump())}
            for ph in ("train", "validation"):
                res = _phase(md, prm, base_cost, rcfg, ph, regime, cache)
                rec[ph] = evaluate.summarise(res, series=False)["metrics"]
                rec[ph + "_daily_sharpe"] = evaluate.daily_sharpe(res)
            trials.append(rec)
            log.info("trial %s train %.2f val %.2f", ov, rec["train"]["sharpe"], rec["validation"]["sharpe"])
        if not trials:
            raise RuntimeError("no valid configuration in the search space")
        best, scores = optimize.select(trials, pcfg.search)
        for t, sc in zip(trials, scores):
            t["stability_score"] = sc
        sel = PairsParams(**(base | trials[best]["overrides"]))
        run.write("trials.json", {"trials": trials, "invalid": invalid, "selected_index": best,
                                  "selected_overrides": trials[best]["overrides"],
                                  "sensitivity": optimize.sensitivity(trials, pcfg.search, best),
                                  "selection_rule": optimize.__doc__.strip()})
        # Selected configuration: full summaries. Test is evaluated here, once, after selection.
        dev = not rcfg.evaluate_test
        access = None if dev else optimize.record_test_access("pairs", sel.model_dump(), run.id)
        phases, raw = {}, {}
        for ph in ("train", "validation") if dev else ("train", "validation", "test", "forward"):
            p_ = getattr(per, ph)
            if md.closes.index.max() < pd.Timestamp(p_.start) + pd.Timedelta(days=30):
                continue
            phases[ph] = {}
            for cname, cost in [("net", base_cost), ("gross", ZERO)]:
                res = _phase(md, sel, cost, rcfg, ph, regime, cache)
                phases[ph][cname] = evaluate.summarise(res, regime)
                if cname == "net":
                    raw[ph] = res
            phases[ph]["break_even_cost_bps"] = evaluate.break_even_cost_bps(phases[ph]["gross"], phases[ph]["net"])
            phases[ph]["funnel"] = [w["counts"] | {"formation_end": w["formation_end"]} for w in raw[ph]["windows"]]
            phases[ph]["stage_failed"] = pd.DataFrame([w["stage_failed"] for w in raw[ph]["windows"]]).fillna(0).sum().to_dict()
        cost_sens = {}
        if "test" in phases:
            for cname, cost in list(rcfg.costs.items()) + [("zero", ZERO)]:
                res = _phase(md, sel, cost, rcfg, "test", regime, cache)
                cost_sens[cname] = evaluate.summarise(res, series=False)["metrics"]
        # Experimental variants: run alongside the baseline, never selected automatically.
        experimental = {}
        for k, vals in pcfg.experimental.items():
            for v in vals:
                try:
                    prm = PairsParams(**(sel.model_dump() | {k: v}))
                except Exception as e:
                    experimental[f"{k}={v}"] = {"error": str(e).splitlines()[0]}
                    continue
                if not dev:
                    optimize.record_test_access("pairs", prm.model_dump(), run.id)
                experimental[f"{k}={v}"] = {ph: evaluate.summarise(_phase(md, prm, base_cost, rcfg, ph, regime, cache), series=False)["metrics"]
                                            for ph in ("validation", "test") if ph in phases}
        dsr = None
        if "test" in raw:
            r = raw["test"]["equity"].pct_change().dropna()
            dsr = metrics.deflated_sharpe(r, [t["validation_daily_sharpe"] for t in trials])
        ptable = pair_table({ph: raw[ph] for ph in raw if ph != "forward"}, rcfg.initial_capital, sel)
        top = ptable.pair.head(8).tolist() if len(ptable) else []
        charts_data = {pk: spread_series(md, pk, raw.get("test", raw.get("validation")), sel) for pk in top}
        g = lambda ph, k: phases.get(ph, {}).get(k, {}).get("metrics", {})  # noqa: E731
        verdict = (classify.classify_development(g("train", "net"), g("validation", "net")) if dev else
                   classify.classify(g("train", "net"), g("validation", "net"), g("test", "net"), g("test", "gross"),
                                    cost_sens.get("conservative", {}), dsr, trials[best]["stability_score"], True))
        survivorship = SURVIVORSHIP_NOTE
        summary = {
            "run_id": run.id, "strategy": "pairs", "strategy_version": VERSION,
            "data_period": data["data_period"], "adjustment_probe": data.get("adjustment_probe"),
            "periods": rcfg.periods, "selected_params": sel, "selected_overrides": trials[best]["overrides"],
            "n_trials": len(trials), "n_invalid": len(invalid), "test_access": access, "deflated_sharpe_test": dsr,
            "phases": phases, "cost_sensitivity": cost_sens, "experimental": experimental,
            "regime_thresholds": thr, "classification": verdict, "survivorship": survivorship,
            "cost_assumptions": {k: v.model_dump() for k, v in rcfg.costs.items()},
            "borrow_assumption": "Every stock assumed borrowable at the scenario's general-collateral fee unless listed "
                                 "in hard_to_borrow / not_shortable. Actual availability unknown (assumption).",
            "pairs_tested_total": int(sum(w["candidate_pairs"] for ph in phases.values() for w in ph.get("funnel", []))),
            "spread_charts": charts_data,
        }
        run.write("summary.json", summary)
        run.write("pairs_table.json", ptable.replace({np.nan: None}).to_dict("records"))
        if "test" in raw and len(raw["test"]["trades"]):
            raw["test"]["trades"].to_csv(run.dir / "test_trades.csv", index=False)
        data["coverage"].to_csv(run.dir / "coverage.csv", index=False)
        pd.concat([s.assign(phase=ph) for ph, s in data["screens"].items()]).to_csv(run.dir / "universe_screen.csv", index=False)
        _report(run, summary, ptable, trials, best, md, data)
        headline = {ph: phases[ph]["net"]["metrics"].get("sharpe") for ph in phases}
        run.finish("completed", data_period=data["data_period"], classification=verdict["classification"],
                   headline={"net_sharpe": headline, "n_trials": len(trials)})
    except Exception as e:
        run.manifest["errors"].append(f"{type(e).__name__}: {e}")
        run.finish("failed")
        raise
    return run


def _report(run, s, ptable, trials, best, md, data):
    import matplotlib.pyplot as plt
    report.equity_chart(s["phases"], run.dir / "equity.png", "Pairs Trading: selected configuration")
    if s["cost_sensitivity"]:
        report.cost_chart({k: v for k, v in s["cost_sensitivity"].items()}, run.dir / "costs.png", "Pairs: cost sensitivity")
    if s["spread_charts"]:
        pk, c = next(iter(s["spread_charts"].items()))
        if c:
            fig, ax = plt.subplots(2, 1, figsize=(10, 5), sharex=True)
            dts = pd.to_datetime(c["dates"])
            ax[0].plot(dts, c["spread"], lw=0.8)
            ax[0].set_ylabel("log spread")
            ax[1].plot(dts, c["z"], lw=0.8)
            for t in c["trades"]:
                ax[1].axvspan(pd.Timestamp(t["entry_date"]), pd.Timestamp(t["exit_date"]), color="g" if t["pnl"] > 0 else "r", alpha=0.15)
            for lvl in (-2, 2):
                ax[1].axhline(lvl, ls="--", c="grey", lw=0.6)
            ax[0].set_title(f"{pk}: spread and z-score in traded windows (historical backtest, hypothetical)", fontsize=9)
            fig.tight_layout()
            fig.savefig(run.dir / "top_pair.png", dpi=110)
            plt.close(fig)
    ph = s["phases"]
    rows = {f"{k} net": v["net"]["metrics"] for k, v in ph.items()} | {f"{k} gross": v["gross"]["metrics"] for k, v in ph.items()}
    funnel = ""
    for name, v in ph.items():
        tot = pd.DataFrame(v["funnel"]).drop(columns=["formation_end"]).sum().to_dict() if v["funnel"] else {}
        funnel += f"- **{name}** ({len(v['funnel'])} formation windows): " + ", ".join(f"{k} {int(x)}" for k, x in tot.items()) + "\n"
    cov = data["coverage"]
    top = ptable.head(10)
    cols = [c for c in ("pair", "industry", "rank_score", "validation_median_eg_p", "test_median_eg_p", "test_half_life",
                        "test_trades", "test_win_rate", "test_net_pnl", "test_sharpe", "consistent_val_test") if c in top]
    exp = "\n".join(f"- {k}: " + ", ".join(f"{p} Sharpe {report.fmt(m.get('sharpe'))}" for p, m in v.items() if isinstance(m, dict))
                    for k, v in s["experimental"].items()) or "none"
    v = s["classification"]
    sections = [
        ("Executive summary", f"**Classification: {v['classification']}.** " + " ".join(v["reasons"]) +
         f"\n\nSelected from {s['n_trials']} configurations ({s['n_invalid']} invalid combinations skipped). "
         f"Deflated Sharpe ratio on test (vs {s['n_trials']} trials): {report.fmt(s['deflated_sharpe_test'])}. "
         + (f"Test-set evaluations recorded so far: {s['test_access']['test_evaluations_total']} "
            f"({s['test_access']['distinct_configs_on_test']} distinct configurations)." if s["test_access"]
            else "Development run: the test period was not evaluated.")),
        ("Research configuration", f"Selected overrides: `{s['selected_overrides']}`.\n\nFull parameters are in `summary.json` and `config.json`."),
        ("Data coverage", f"Data available {s['data_period']['first']} to {s['data_period']['last']}. "
         f"{int(cov.used.sum())} of {len(cov)} universe symbols used. Provider: Twelve Data, adjustment `{cov.adjust.dropna().unique().tolist()}`. "
         f"Adjustment probe: {s['adjustment_probe']}.\n\n**Survivorship:** {s['survivorship']}\n\nPer-symbol coverage: `coverage.csv`."),
        ("Methodology", "Follows `docs/strategies/PAIRS_TRADING.md`: same-industry economic prior, return-correlation pre-filter "
         "(not proof), Engle-Granger in both directions (Bonferroni x2) with Benjamini-Hochberg FDR across all tested pairs, "
         "positive hedge ratio, half-life band, beta-stability and cost-tradability filters, Johansen recorded as a cross-check. "
         "Walk-forward formation/trading windows; log-price spread z-score rules; signals at the close, fills at the next open; "
         "rolling-ADF breakdown exits; time stop in half-lives."),
        ("Candidate discovery funnel (sums over formation windows)", funnel),
        ("Backtest results (selected configuration)", report.metrics_table(rows) +
         "\n![equity](equity.png)\n\nBreak-even all-in cost (bps per $ traded): " +
         ", ".join(f"{k} {report.fmt(x['break_even_cost_bps'], nd=1)}" for k, x in ph.items())),
        ("Cost sensitivity (test period)", "\n".join(f"- {k}: Sharpe {report.fmt(m.get('sharpe'))}, total {report.fmt(m.get('total_return'), True)}"
                                                    for k, m in s["cost_sensitivity"].items()) + "\n\n![costs](costs.png)"),
        ("Risk analysis", "\n".join(f"- {k}: avg gross {report.fmt(x['net']['metrics'].get('avg_gross_exposure'), True)}, "
                                    f"avg |beta| exposure {report.fmt(x['net']['metrics'].get('avg_abs_beta_exposure'), True)}, "
                                    f"avg max sector net {report.fmt(x['net']['metrics'].get('avg_max_sector_net'), True)}, "
                                    f"ES95 {report.fmt(x['net']['metrics'].get('es_95'), True)}, by regime {x['net'].get('by_regime')}"
                                    for k, x in ph.items())),
        ("Top-ranked pairs", (report.df_table(top[cols]) if len(top) else "No pairs selected.") + "\n\n![pair](top_pair.png)"),
        ("Experimental variants (not selected; reported separately)", exp),
        ("Out-of-sample evaluation", "The test period was not used for selection. The selected configuration and each experimental variant "
         "were evaluated on it once in this run; earlier evaluations are counted in `results/pairs/test_access/`."),
        ("Limitations", "- " + "\n- ".join([s["survivorship"], s["borrow_assumption"],
                                             "Dividends are inside adjusted prices; no separate dividend cash flows (short legs pay them through price).",
                                             "Fractional adjusted shares; no rebate interest on short proceeds; flat cost model per scenario plus square-root impact.",
                                             "Formation p-values have low power on one year of data; selection is not proof of cointegration.",
                                             "Results are one historical path; Sharpe standard errors are reported in summary.json."])),
        ("Final classification", f"**{v['classification']}**: " + " ".join(v["reasons"])),
    ]
    report.write_markdown(run.dir / "report.md", sections, f"Pairs Trading research run {run.id}")
