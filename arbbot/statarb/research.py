"""Statistical arbitrage research run: factor diagnostics on training data, trials on train/validation,
stability-aware selection, one test evaluation, cost scenarios and experimental variants
(STATISTICAL_ARBITRAGE.md Sections 28-32)."""
from __future__ import annotations

import logging

import numpy as np
import pandas as pd

from arbbot.common import classify, dataset, evaluate, metrics, optimize, report
from arbbot.common.config import CostScenario, ResearchConfig
from arbbot.common.registry import Run
from arbbot.statarb import VERSION, factors
from arbbot.statarb.config import StatArbConfig, StatArbParams
from arbbot.statarb.engine import backtest
from arbbot.universe import SURVIVORSHIP_NOTE

log = logging.getLogger(__name__)
ZERO = CostScenario(half_spread_bps=0, slippage_bps=0, impact_bps_at_1pct_adv=0, borrow_bps_annual=0)


def _phase(md, params, cost, rcfg, ph):
    per = getattr(rcfg.periods, ph)
    f = rcfg.universe.filters
    return backtest(md, params, cost, rcfg.initial_capital, per.start, per.end, f.min_price, f.min_dollar_volume)


def _diagnostics(md, rcfg, params) -> dict:
    """Factor and residual diagnostics on the last estimation window of the training period only."""
    end = pd.Timestamp(rcfg.periods.train.end)
    r = np.log(md.closes.loc[:end]).diff().iloc[-params.estimation_window:]
    r = r.loc[:, r.notna().all()]
    if r.shape[1] < 10:
        return {}
    d = factors.diagnostics(r, md.info["sector"], k=params.n_factors, seed=rcfg.random_seed)
    corr = r.corr()
    order = md.info["sector"].reindex(corr.index).sort_values().index
    d["corr_matrix_sorted"] = {"symbols": list(order), "sectors": md.info["sector"].reindex(order).tolist(),
                               "values": corr.loc[order, order].round(3).values.tolist()}
    return d


def run(rcfg: ResearchConfig, scfg: StatArbConfig, data: dict | None = None) -> Run:
    run = Run("statarb", VERSION)
    run.write("config.json", {"research": rcfg, "statarb": scfg})
    try:
        data = data or dataset.load(rcfg)
        md = data["md"]
        per = rcfg.periods
        thr = dataset.regime_thresholds(md, per.train.start, per.train.end)
        regime = metrics.regime_labels(md.market, thr)
        base_cost = rcfg.costs[rcfg.selection_cost_scenario]
        base = scfg.params.model_dump()
        trials, invalid = [], []
        for ov in optimize.candidates(scfg.search, scfg.search_mode, rcfg.max_trials, rcfg.random_seed):
            try:
                prm = StatArbParams(**(base | ov))
            except Exception as e:
                invalid.append({"overrides": ov, "error": str(e).splitlines()[0]})
                continue
            rec = {"overrides": ov, "hash": optimize.config_hash(prm.model_dump())}
            for ph in ("train", "validation"):
                res = _phase(md, prm, base_cost, rcfg, ph)
                rec[ph] = evaluate.summarise(res, series=False)["metrics"]
                rec[ph + "_daily_sharpe"] = evaluate.daily_sharpe(res)
            trials.append(rec)
            log.info("trial %s train %.2f val %.2f", ov, rec["train"]["sharpe"], rec["validation"]["sharpe"])
        if not trials:
            raise RuntimeError("no valid configuration in the search space")
        best, scores = optimize.select(trials, scfg.search)
        for t, sc in zip(trials, scores):
            t["stability_score"] = sc
        sel = StatArbParams(**(base | trials[best]["overrides"]))
        run.write("trials.json", {"trials": trials, "invalid": invalid, "selected_index": best,
                                  "selected_overrides": trials[best]["overrides"],
                                  "sensitivity": optimize.sensitivity(trials, scfg.search, best),
                                  "selection_rule": optimize.__doc__.strip()})
        dev = not rcfg.evaluate_test
        access = None if dev else optimize.record_test_access("statarb", sel.model_dump(), run.id)
        phases, raw = {}, {}
        for ph in ("train", "validation") if dev else ("train", "validation", "test", "forward"):
            p_ = getattr(per, ph)
            if md.closes.index.max() < pd.Timestamp(p_.start) + pd.Timedelta(days=30):
                continue
            phases[ph] = {}
            for cname, cost in [("net", base_cost), ("gross", ZERO)]:
                res = _phase(md, sel, cost, rcfg, ph)
                phases[ph][cname] = evaluate.summarise(res, regime)
                if cname == "net":
                    raw[ph] = res
                    phases[ph]["net"]["avg_positions"] = float(res["positions"].mean())
                    phases[ph]["net"]["avg_factors"] = float(res["k_used"].mean()) if len(res["k_used"]) else None
                    phases[ph]["net"]["avg_valid_signals"] = float(res["n_valid"].mean()) if len(res["n_valid"]) else None
                    phases[ph]["net"]["max_factor_exposure"] = float(res["max_factor_exposure"].max()) if len(res["max_factor_exposure"]) else None
            phases[ph]["break_even_cost_bps"] = evaluate.break_even_cost_bps(phases[ph]["gross"], phases[ph]["net"])
        cost_sens = {}
        if "test" in phases:
            for cname, cost in list(rcfg.costs.items()) + [("zero", ZERO)]:
                cost_sens[cname] = evaluate.summarise(_phase(md, sel, cost, rcfg, "test"), series=False)["metrics"]
        experimental = {}
        for k, vals in scfg.experimental.items():
            for v in vals:
                try:
                    prm = StatArbParams(**(sel.model_dump() | {k: v}))
                except Exception as e:
                    experimental[f"{k}={v}"] = {"error": str(e).splitlines()[0]}
                    continue
                if not dev:
                    optimize.record_test_access("statarb", prm.model_dump(), run.id)
                experimental[f"{k}={v}"] = {ph: evaluate.summarise(_phase(md, prm, base_cost, rcfg, ph), series=False)["metrics"]
                                            for ph in ("validation", "test") if ph in phases}
        # Model comparison: the sector-regression factor model alongside the PCA baseline (or vice versa).
        alt = "sector" if sel.model == "pca" else "pca"
        experimental[f"model={alt}"] = {ph: evaluate.summarise(_phase(md, StatArbParams(**(sel.model_dump() | {"model": alt})), base_cost, rcfg, ph),
                                                              series=False)["metrics"] for ph in ("validation", "test") if ph in phases}
        if not dev:
            optimize.record_test_access("statarb", sel.model_dump() | {"model": alt}, run.id)
        dsr = None
        if "test" in raw:
            r = raw["test"]["equity"].pct_change().dropna()
            dsr = metrics.deflated_sharpe(r, [t["validation_daily_sharpe"] for t in trials])
        diag = _diagnostics(md, rcfg, sel)
        g = lambda ph, k: phases.get(ph, {}).get(k, {}).get("metrics", {})  # noqa: E731
        verdict = (classify.classify_development(g("train", "net"), g("validation", "net")) if dev else
                   classify.classify(g("train", "net"), g("validation", "net"), g("test", "net"), g("test", "gross"),
                                    cost_sens.get("conservative", {}), dsr, trials[best]["stability_score"], True))
        last = raw.get("test", raw.get("validation"))
        summary = {
            "run_id": run.id, "strategy": "statarb", "strategy_version": VERSION,
            "data_period": data["data_period"], "adjustment_probe": data.get("adjustment_probe"),
            "periods": rcfg.periods, "selected_params": sel, "selected_overrides": trials[best]["overrides"],
            "n_trials": len(trials), "n_invalid": len(invalid), "test_access": access, "deflated_sharpe_test": dsr,
            "universe_size": int(md.closes.shape[1]), "phases": phases, "cost_sensitivity": cost_sens,
            "experimental": experimental, "regime_thresholds": thr, "classification": verdict,
            "survivorship": SURVIVORSHIP_NOTE, "diagnostics_train": diag,
            "cost_assumptions": {k: v.model_dump() for k, v in rcfg.costs.items()},
            "borrow_assumption": "Every stock assumed borrowable at the scenario's general-collateral fee unless listed "
                                 "in hard_to_borrow / not_shortable. Actual availability unknown (assumption).",
            "last_portfolio": last["snapshot"] if last else None,
            "sector_of": md.info["sector"].to_dict(),
        }
        run.write("summary.json", summary)
        if "test" in raw and len(raw["test"]["trades"]):
            raw["test"]["trades"].to_csv(run.dir / "test_position_episodes.csv", index=False)
        data["coverage"].to_csv(run.dir / "coverage.csv", index=False)
        pd.concat([s.assign(phase=ph) for ph, s in data["screens"].items()]).to_csv(run.dir / "universe_screen.csv", index=False)
        _report(run, summary, data)
        headline = {ph: phases[ph]["net"]["metrics"].get("sharpe") for ph in phases}
        run.finish("completed", data_period=data["data_period"], classification=verdict["classification"],
                   headline={"net_sharpe": headline, "n_trials": len(trials)})
    except Exception as e:
        run.manifest["errors"].append(f"{type(e).__name__}: {e}")
        run.finish("failed")
        raise
    return run


def _report(run, s, data):
    import matplotlib.pyplot as plt
    report.equity_chart(s["phases"], run.dir / "equity.png", "Statistical Arbitrage: selected configuration")
    if s["cost_sensitivity"]:
        report.cost_chart(s["cost_sensitivity"], run.dir / "costs.png", "Stat arb: cost sensitivity")
    d = s["diagnostics_train"]
    if d:
        fig, ax = plt.subplots(1, 3, figsize=(13, 3.6))
        ev = d["eigenvalues"][:20]
        ax[0].bar(range(1, len(ev) + 1), ev)
        ax[0].axhline(d["mp_edge"], ls="--", c="r", lw=0.8, label=f"noise edge {d['mp_edge']:.2f}")
        ax[0].set_title("Eigenvalues (train window)", fontsize=9)
        ax[0].legend(fontsize=7)
        ax[1].plot(range(1, len(ev) + 1), np.cumsum(d["explained"][:20]), "o-", ms=3)
        ax[1].set_title("Cumulative explained variance", fontsize=9)
        e, c = np.array(d["residual"]["hist_edges"]), np.array(d["residual"]["hist_counts"])
        ax[2].bar((e[:-1] + e[1:]) / 2, c / c.sum() / (e[1] - e[0]), width=e[1] - e[0])
        xs = np.linspace(-6, 6, 200)
        ax[2].plot(xs, np.exp(-xs ** 2 / 2) / np.sqrt(2 * np.pi), "r", lw=0.8, label="normal")
        ax[2].set_yscale("log")
        ax[2].set_title("Standardised residual returns", fontsize=9)
        ax[2].legend(fontsize=7)
        fig.suptitle("Historical data, training period only", fontsize=9)
        fig.tight_layout()
        fig.savefig(run.dir / "factors.png", dpi=110)
        plt.close(fig)
    ph = s["phases"]
    rows = {f"{k} net": v["net"]["metrics"] for k, v in ph.items()} | {f"{k} gross": v["gross"]["metrics"] for k, v in ph.items()}
    cov = data["coverage"]
    v = s["classification"]
    exp = "\n".join(f"- {k}: " + ", ".join(f"{p} Sharpe {report.fmt(m.get('sharpe'))}" for p, m in val.items() if isinstance(m, dict))
                    for k, val in s["experimental"].items()) or "none"
    diag_txt = "n/a"
    if d:
        diag_txt = (f"{d['n_stocks']} stocks, {d['n_days']} days ({d['start']} to {d['end']}). Mean pairwise correlation "
                    f"{d['mean_corr']:.3f}. PC1 explains {d['explained'][0]:.1%}; first 5 explain {sum(d['explained'][:5]):.1%}. "
                    f"Noise edge {d['mp_edge']:.2f}: {d['n_above_edge']} eigenvalues above it. Residual excess kurtosis "
                    f"{d['residual']['excess_kurtosis']:.2f}; share |z|>3 {d['residual']['share_abs_gt3']:.2%} (normal 0.27%); "
                    f"mean lag-1 autocorrelation {d['residual']['lag1_autocorr']:.4f}.\n\n"
                    f"[Experimental] clustering vs sector labels: hierarchical ARI {d['clustering_experimental']['hierarchical_ari_vs_sector']:.2f}, "
                    f"k-means on loadings ARI {d['clustering_experimental']['kmeans_loadings_ari_vs_sector']:.2f}.\n\n![factors](factors.png)")
    sections = [
        ("Executive summary", f"**Classification: {v['classification']}.** " + " ".join(v["reasons"]) +
         f"\n\nSelected from {s['n_trials']} configurations. Deflated Sharpe on test: {report.fmt(s['deflated_sharpe_test'])}. "
         + (f"Test-set evaluations recorded so far: {s['test_access']['test_evaluations_total']}." if s["test_access"]
            else "Development run: the test period was not evaluated.")),
        ("Research configuration", f"Universe size {s['universe_size']}. Selected overrides: `{s['selected_overrides']}`. "
         f"Parameters: `{s['selected_params'].model_dump() if hasattr(s['selected_params'], 'model_dump') else s['selected_params']}`."),
        ("Data coverage", f"Data available {s['data_period']['first']} to {s['data_period']['last']}. {int(cov.used.sum())} of "
         f"{len(cov)} universe symbols used. Adjustment probe: {s['adjustment_probe']}.\n\n**Survivorship:** {s['survivorship']}"),
        ("Methodology", "Follows `docs/strategies/STATISTICAL_ARBITRAGE.md`: rolling factor model (PCA on the correlation matrix of the "
         "trailing window, or market + leave-one-out sector regression), residual returns, OU/AR(1) s-scores on cumulative residuals "
         "with a mean-reversion filter, dead band and clipping, projection onto dollar/factor/sector neutrality, position caps, gross "
         "scaling, partial adjustment; signals at the close, fills at the next open."),
        ("Factor and residual diagnostics (training data)", diag_txt),
        ("Backtest results (selected configuration)", report.metrics_table(rows) + "\n![equity](equity.png)\n\nBreak-even cost (bps per $ traded): "
         + ", ".join(f"{k} {report.fmt(x['break_even_cost_bps'], nd=1)}" for k, x in ph.items())),
        ("Cost sensitivity (test period)", "\n".join(f"- {k}: Sharpe {report.fmt(m.get('sharpe'))}, total {report.fmt(m.get('total_return'), True)}"
                                                    for k, m in s["cost_sensitivity"].items()) + "\n\n![costs](costs.png)"),
        ("Risk analysis", "\n".join(f"- {k}: avg gross {report.fmt(x['net']['metrics'].get('avg_gross_exposure'), True)}, avg |beta| "
                                    f"{report.fmt(x['net']['metrics'].get('avg_abs_beta_exposure'), True)}, max factor exposure "
                                    f"{report.fmt(x['net'].get('max_factor_exposure'), nd=4)}, avg positions {report.fmt(x['net'].get('avg_positions'), nd=1)}, "
                                    f"by regime {x['net'].get('by_regime')}" for k, x in ph.items())),
        ("Experimental and alternative models (not selected; reported separately)", exp),
        ("Out-of-sample evaluation", "Test data were not used for selection; evaluations are counted in `results/statarb/test_access/`."),
        ("Limitations", "- " + "\n- ".join([s["survivorship"], s["borrow_assumption"],
                                             "Dividends are inside adjusted prices; no separate dividend cash flows.",
                                             "Factor exposures are measured with estimated loadings; realised exposures differ.",
                                             "One historical path per configuration; see Sharpe standard errors in summary.json."])),
        ("Final classification", f"**{v['classification']}**: " + " ".join(v["reasons"])),
    ]
    report.write_markdown(run.dir / "report.md", sections, f"Statistical Arbitrage research run {run.id}")
