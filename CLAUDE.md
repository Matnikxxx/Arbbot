# CLAUDE.md: permanent project instructions for Arbbot

Arbbot is a research project for two **separate** equity strategies:

| Strategy | Authoritative reference | Scope |
|---|---|---|
| Pairs Trading | [`docs/strategies/PAIRS_TRADING.md`](docs/strategies/PAIRS_TRADING.md) | Two-stock spreads: cointegration, hedge ratios, spread z-scores |
| Multi-Stock Statistical Arbitrage | [`docs/strategies/STATISTICAL_ARBITRAGE.md`](docs/strategies/STATISTICAL_ARBITRAGE.md) | Many-stock factor-residual strategies: PCA/factor models, residual s-scores, neutral portfolios |

These two documents are the **authoritative strategy references for all future development.** Their charts and numbers are synthetic or hypothetical teaching examples. They are not evidence that either strategy is profitable on real data.

## 1. Before touching strategy work

1. Read the **whole** corresponding document (not only the section you think applies) before changing, designing or running anything for that strategy. Pairs work: `PAIRS_TRADING.md`. Statistical Arbitrage work: `STATISTICAL_ARBITRAGE.md`. Work on shared infrastructure that both use (data, costs, metrics): read the sections on data, costs and validation in both.
2. Follow the documented mathematics and each document's own **implementation checklist** (Pairs Section 27; Stat Arb Section 32). Apply the documented formulas, timing rules and validation rules.
3. Do not introduce a method that contradicts a document without explaining and justifying the change (see Section 6 below).

## 2. Rules that apply to every strategy task

- **Label the evidence.** State whether each method is **[Established]**, **[Common practice]** or **[Experimental]** (the documents tag their methods). Say which one a new component is. Experimental methods require a plain baseline (the documented classical method) to be run alongside, and must be stated as experimental in any report.
- **State assumptions and limitations.** Every new component, parameter or result summary names its assumptions and where it can fail. The documents list these per method; carry them forward.
- **Costs and borrow are never optional.** Report results net of spread, slippage, commission, borrow fee by stock-day and dividends owed on shorts. Gross-only results must be labelled gross and never presented as performance. Compute and report break-even cost.
- **Timing.** Signal from data through the close of day *t*; execute after *t*; P&L from *t+1*. Every estimated quantity (hedge ratios, betas, PCA, thresholds, half-lives, cluster assignments, standardisation) uses only data available at the decision time. Fitting on the full sample and then trading inside it is look-ahead.
- **Point-in-time data.** Point-in-time universe including delisted names; consistent corporate-action adjustments (verify what the data vendor's adjustment setting does; do not assume); permanent identifiers rather than tickers where possible. Survivor-biased universes are not acceptable for results.
- **Statistically unusual is not profitable.** A significant cointegration test, an extreme z-score or an extreme residual is a candidate, not a trade. It becomes a trade only if expected gain exceeds all costs and it fits risk limits (Pairs Sections 7.5 and 17; Stat Arb Sections 16.4 and 25).
- **Count trials.** Record every parameter set, universe, window, pair list and variant tried. Multiple-testing and snooping corrections (deflated Sharpe, higher t-ratio hurdles) apply to the full trial count.
- **Validate honestly.** Walk-forward with frozen parameters; train / validation / test with the final test set touched once; purging and embargo for overlapping samples; cross-sectional holdout (stocks or pairs); results across regimes. Report distributions and uncertainty, not a single best run.
- **Reporting.** Net-of-cost metrics, exposures (gross, net, beta, sector, factor), turnover, capacity, drawdown, results by regime, P&L attribution and stress tests, per the Section 26 (Pairs) and Section 31 (Stat Arb) checklists. Synthetic or hypothetical output is always labelled as such. Never cherry-pick seeds, pairs, periods or windows; if a seed or sample is selected, say so.
- **Document faithfully.** Do not claim a source says more than was verified. Never invent references. If a reference cannot be verified, say so.

## 3. Applying the documents at each stage of future work

| Stage | What the documents require |
|---|---|
| Historical data research | Point-in-time, adjusted consistently, gaps and bad ticks handled, vendor adjustment semantics verified, delisted names included. |
| Universe selection | Liquidity (ADV and participation caps), price, history length, borrow availability, event exclusions, as of each date (Stat Arb Section 4; Pairs Section 7). |
| Candidate discovery | Pairs: economic prior first, then distance, clustering or cointegration funnel; multiple-testing accounting (Pairs Sections 7-8). Stat Arb: factor model, residual and clustering diagnostics, random-matrix noise edge (Stat Arb Sections 5, 8-13, 17-18). |
| Statistical testing | Pairs: ADF on legs and spread with Engle-Granger critical values, Johansen cross-check, half-life, tests re-run on rolling windows. Stat Arb: factor-count rule, residual stationarity, AR(1) mean-reversion filter, awareness of estimation noise. |
| Signal development | Pairs: spread z-score, entry/exit/stop/time-stop rules defined before testing. Stat Arb: residual s-score or standardised residual, dead band, clipping, neutralisation. Rules are fixed before looking at test data. |
| Historical backtesting | Strict timing, realistic fills, full cost and borrow model, per-stock costs, exposure measurement with *estimated* betas, trial counts. |
| Parameter optimisation | Only on training/validation data; prefer few parameters; examine stability of neighbouring values; record all trials; never tune on the final test set. |
| Walk-forward and out-of-sample | Pairs Section 24; Stat Arb Section 29. Include stressed periods. Compare to null benchmarks. |
| Performance and risk analysis | Pairs Section 26; Stat Arb Sections 27 and 31. Factor-adjusted alpha for stat arb; break analysis for pairs. |
| Paper trading | Only after validated out-of-sample results are reviewed by the user. Orders only on explicit user instruction. Paper results are tracked separately from backtests and never mixed into them. |
| Strategy improvements | Treat as new hypotheses: justify, test out of sample against the documented baseline, record trials, update the document (Section 6). |

## 4. Keep the strategies independent

Pairs Trading and Multi-Stock Statistical Arbitrage are **separate strategies and must never be combined into one trading model.** Each has its own:

- research methodology and notebooks or scripts,
- signal-generation logic,
- backtesting engine (or an explicitly strategy-parameterised run of shared code, never one merged model),
- parameters and configuration files,
- performance reports and result files,
- risk analysis.

Required layout (create directories only when real work needs them):

```
arbbot/
  twelvedata.py, ...      shared infrastructure only (see below)
  pairs/                  Pairs Trading code only
  statarb/                Statistical Arbitrage code only
  ict/                    ICT research code only (rules in research/ICT/)
configs/pairs/            Pairs parameters
configs/statarb/          Stat arb parameters
configs/ict/              ICT parameters (pre-registered trials)
results/pairs/            Pairs research and backtest outputs
results/statarb/          Stat arb research and backtest outputs
results/ict/              ICT research outputs
tests/pairs/, tests/statarb/, tests/ict/
```

ICT strategies (`research/ICT/`) are a third, separate research family under the same independence rules. Their data comes from HistData.com one-minute CFD bars (Dukascopy rate-limited every request), cached under `data/` (licence not verified; never committed). HistData has no ask prices, so ICT costs use an assumed spread. The first three forward tests were stopped and voided on 2026-12-26 (look-ahead bug). A new one, without orders, runs cards 37, 39, 40, 50 and 371 (card 37 with a fixed take profit) from 2026-12-28; the last two joined later with their own balances (`arbbot/ict/forward_set.py`); see `forward/README.md`.

Rules:

- `arbbot/pairs/` must not import from `arbbot/statarb/` and vice versa. No shared signal, portfolio or position state.
- Result files, reports and metrics from the two strategies are stored, named and reported separately. Never average, blend or net their results into one performance number.
- **Shared infrastructure is allowed where it is strategy-neutral:** market-data retrieval (`arbbot/twelvedata.py`), trading calendar, corporate-action handling, generic metric calculators (Sharpe, drawdown), generic cost and borrow primitives. Shared code takes strategy-specific values as arguments; defaults for one strategy are not silently inherited by the other. Changing shared code requires re-checking both strategies' tests.
- A stock traded by both strategies in the future is a portfolio-level operational concern for the user to decide; do not solve it by merging models.

## 5. Security and data handling

- The Twelve Data key is read **only** from the environment variable `TWELVE_DATA_API_KEY` (GitHub Actions: `${{ secrets.TWELVE_DATA_API_KEY }}`). Never hardcode, log, print, commit or expose it, including in dashboard responses and error messages.
- Brokerage (Alpaca) keys and any other secrets are never written to files, commits or logs. Secrets pasted in chat must be treated as compromised and the user reminded to rotate them.
- `data/` and `.env*` are git-ignored; keep it that way. Do not commit raw vendor data without checking the vendor's licence.
- Do not place orders, enable paper or live trading, or add scheduled trading jobs unless the user explicitly asks in that message.

## 6. Changing a documented method

If a method, formula, rule or parameter convention conflicts with the strategy document:

1. State the conflict and the reason for departing from the document.
2. Say whether the new method is Established, Common practice or Experimental, with a verified source (or say none was verified).
3. Give its assumptions and limitations.
4. Test it out of sample against the documented baseline, counting it as an additional trial.
5. Update the strategy document (including its verification notes) in the same change, so the document stays authoritative. If the user declines the change, the document wins.

If the documents contain an error, say so, correct the document in a clearly described change, and note what depended on the wrong statement. Never silently diverge.

## 7. Known open items (carry forward; remove when resolved)

- **ICT results before 2026-12-26 are void.** The ICT entry engine had a look-ahead bug (orders live before the MSS that confirms the setup). Cards 11 to 21 and all three forward ledgers are invalid; see `research/ICT/22_PROP_CHALLENGE_SEARCH/strategy.md`. Any new entry engine must first show no edge on a random walk at zero cost (`tests/ict/test_ict.py`), and a win rate or t-statistic that looks too good is a reason to look for a bug.

- **HistData clock (fixed 2026-12-27).** From 2019 the feed changes clocks on European dates; about four weeks a year were read one hour early. ICT results on HistData for 2019-2026 made before the fix have not been re-run, except round 14 (`results/ict/multi14`). See `research/ICT/25_THREE_DOWN_DAYS/strategy.md`.

- **HistData DAX is wrong from 2020-06-15 to about 2023-12-03.** The GRXEUR file holds prices near 3,000 (probably Euro Stoxx 50). Leave those dates out. Rounds that used DAX over them were not re-run (`research/ICT/32_US100_THREE_RULES/strategy.md`).

- **Vendor adjustment.** `arbbot/twelvedata.py` requests `adjust=all` (the vendor documents `all | splits | dividends | none`, default `splits`). The vendor docs do not state plainly whether `all` includes dividends, so every ingest run checks it empirically (`arbbot.quality.probe_adjustment`: KO, `splits` versus `all`, 2018-2019) and stores the answer in `data/prices/_meta.json` and the run's `download_status.json`. Read that probe result before relying on dividend treatment (Pairs Section 18). The docstring has been corrected.
- **Point-in-time universe.** The research universe (`configs/universes/us_largecap.csv`) is current large caps, not point-in-time constituents with delisted names. Every result is therefore survivorship-biased, is labelled so, and can at best be classified "Requires further research". A point-in-time constituent source is needed before any result can be "Promising".
- **Kalman Q scaling.** The platform uses $Q=\frac{\delta}{1-\delta}R\,I$ rather than the absolute $Q$ of Pairs Section 21.4 (documented there as an implementation note, Experimental).
- **Unverified specifics.** The following are flagged in each document's Appendix B as not link-verified: DOI-only references, book citations, the exact s-score and mean-reversion-filter details attributed to Avellaneda and Lee (2010), the 12-month/6-month Gatev et al. windows. Do not treat them as established until checked.
- **Synthetic scripts.** The simulation scripts that produced the documents' charts are not in the repository. Reproduce from each Appendix A if needed.
- **Real-data evidence.** Nothing in the documents shows either strategy is profitable net of costs on real data. The first real-data backtests are hypothesis tests, not confirmations.
