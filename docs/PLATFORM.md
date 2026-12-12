# Arbbot research platform: operation and architecture

Research and historical backtesting only. The platform has no order, account or trading code, and no scheduled jobs. Every backtest result is **hypothetical**: simulated trading on past data with modelled costs. The two strategies, Pairs Trading and Multi-Stock Statistical Arbitrage, are separate. Each has its own engine, configuration, results and classification. Their results are never merged into one number.

The strategy documents are authoritative for methods: [PAIRS_TRADING.md](strategies/PAIRS_TRADING.md) and [STATISTICAL_ARBITRAGE.md](strategies/STATISTICAL_ARBITRAGE.md). This file covers operation.

## 1. How to run it

Everything runs in GitHub Actions, started by hand: open the repository's **Actions** tab, pick a workflow, then click **Run workflow**. There are no schedules.

| Workflow | What it does | Twelve Data credits |
|---|---|---|
| `data-ingest` | Downloads daily OHLCV for the universe into the cache, checks data quality, probes the vendor adjustment, and (if Alpaca secrets exist) cross-checks a few symbols against Alpaca's IEX feed. | About 1 per symbol for the first download. After that, 1 per symbol that needs new days, 0 if current. |
| `pairs-research` | Updates data incrementally, then runs Pairs Trading research: discovery funnel, parameter search on train and validation, one test evaluation, cost scenarios, report. | Same as the update |
| `statarb-research` | Same, for Statistical Arbitrage. | Same as the update |
| `research-comparison` | Compares the latest completed run of each strategy side by side. With `run_strategies` ticked, it first runs both research jobs on the same data. | Same as the update |
| `publish-dashboard` | Deploys `site/` to GitHub Pages (see Section 4). | 0 |
| `ci` | Runs the offline test suite on every push. | 0 |
| `fetch-data` | Older single-purpose download of closes for a symbol list (kept). | 1 per symbol |

Recommended first sequence: `data-ingest`, then `pairs-research` and `statarb-research`, then `research-comparison`, then `publish-dashboard` (optional).

### Inputs

All workflow inputs are optional:

- `universe`. One of:
  - `csv:configs/universes/us_largecap.csv` (default);
  - `symbols:KO,PEP,...`;
  - `exchange:NASDAQ` (vendor stock list; large, so check the credit budget).
- `periods`. The phase ranges in the order train, validation, test and optionally forward. Each range is `start/end`, and ranges are separated by commas. Example: `2016-01-01/2020-12-31,2021-01-01/2022-12-31,2023-01-01/2025-12-31,2026-01-01/2026-12-31`. Periods must be chronological and must not overlap; this is validated.
- `capital`. The initial capital.
- `research_override`. JSON merged over `configs/research.json`. Use it for costs, universe filters, `max_trials` and the seed. Example: `{"universe":{"filters":{"min_price":10}}}`.
- `strategy_config` and `strategy_override`. The strategy parameter file, and JSON merged over it. Use them for parameters, the search grid and experimental variants.
- `max_credits`. The Twelve Data credit budget for this run. The Basic plan gives 8 credits per minute and 800 per day. Downloads stop at the budget and the run is marked `partial`. A rerun resumes where it stopped.
- `timeout_minutes`. The job time limit.

The dashboard's **Configuration** page builds valid override JSON from the published schema, ready to paste into these inputs.

### Local use

```bash
pip install -r requirements.txt
export TWELVE_DATA_API_KEY=...        # never commit it
python -m arbbot.cli ingest --dry-run # plan and credit estimate only
python -m arbbot.cli ingest --max-credits 150
python -m arbbot.cli pairs
python -m arbbot.cli statarb
python -m arbbot.cli compare
python -m arbbot.cli build-site       # site/data and dist/arbbot-dashboard.html
python -m pytest -q
```

## 2. Secrets

| Secret | Used by | Notes |
|---|---|---|
| `TWELVE_DATA_API_KEY` | ingest and research steps | Read only from the environment and sent in a request header, never in a URL. It is not logged, printed or written to results. |
| `ALPACA_API_KEY_ID`, `ALPACA_API_SECRET_KEY` | `data-ingest` (optional) | Market-data validation only, through `data.alpaca.markets`. If these are absent, validation is skipped and recorded as skipped. The Alpaca keys pasted in chat earlier must be rotated before they are added as secrets. |

## 3. Architecture

```
arbbot/
  twelvedata.py     Twelve Data client: throttle (8 credits/min default), retry/backoff, paging, usage counters
  alpaca_data.py    Read-only Alpaca market-data client (IEX vs SIP labelled); no order functions
  store.py          Parquet cache data/prices/<SYM>.parquet + _meta.json; incremental, resumable, credit budget;
                    detects a re-adjusted history (new split/dividend) and refetches instead of splicing
  quality.py        Per-symbol checks, consensus trading calendar, adjustment probe
  universe.py       Candidate sources and per-phase eligibility screen with exclusion reasons
  ingest.py         Data run: plan, download, probe, quality, Alpaca check, coverage
  common/           Strategy-neutral: config models, ledger, metrics, registry, dataset, optimiser,
                    classification, evaluation, report helpers, MarketData
  pairs/            Pairs Trading only: stats tests, discovery funnel, event-driven engine, research run
  statarb/          Stat Arb only: factor models, s-scores, portfolio construction, engine, research run
  compare.py        Side-by-side comparison (no blending)
  dashboard.py      Builds site/data/*.json and the self-contained dist/arbbot-dashboard.html
  cli.py            Command line (no trading command exists)
configs/research.json, configs/pairs/default.json, configs/statarb/default.json, configs/universes/us_largecap.csv
results/<strategy>/<run_id>/   one immutable directory per run (manifest, summary, trials, report, charts)
results/<strategy>/test_access/   one file per use of the test period, across runs
site/                         static dashboard (index.html, app.js, style.css, data/)
```

`arbbot/pairs` and `arbbot/statarb` never import each other, and `arbbot/common` imports neither. A test enforces this.

### Timing and accounting

- **Signal timing.** A signal uses data through the close of day *t*. Its order fills at the open of day *t+1*. P&L accrues from that fill. Every estimate is fitted only on data before the decision: hedge ratios, PCA, betas, thresholds, regime cut-offs and universe screens. Tests confirm this: perturbing or removing future data leaves past results bit-identical.
- **Costs.** Each fill pays half-spread + slippage + square-root impact (`impact_bps_at_1pct_adv * sqrt(participation / 1%)`) + commission per share. Fills are capped at `max_participation` of the 20-day dollar volume.
- **Borrow and dividends.** Borrow accrues daily on short market value. Prices are vendor-adjusted, so dividends are inside returns; a short pays them through its price path and is not charged again.
- **Reconciliation.** The ledger reconciles equity to capital + realised + unrealised − costs − borrow at the end of every run, and fails loudly otherwise.
- **Cost scenarios.** Three scenarios are run: optimistic, base and conservative. Zero cost is also run, and is shown only as "gross".
- **Rejected orders.** Not-shortable symbols are rejected and counted.

### Selection and honesty controls

- **Search space.** Parameter search runs on train and validation only.
- **Selection score.** Each configuration scores min(train, validation) net Sharpe. The score used is the median of that across the configuration and its one-step neighbours, so a stable region beats a spike.
- **Test period.** The selected configuration is evaluated on test once per run, and the access is logged.
- **Multiple testing.** A deflated Sharpe ratio is computed using all trials.
- **Experimental variants.** These are reported next to the baseline and are never auto-selected: the Kalman hedge, `inverse_vol` sizing, the Marchenko-Pastur factor count and the alternative factor model.
- **Classification** (`arbbot/common/classify.py`). The classes are Promising, Requires further research, Unstable, Insufficient data, Not economically viable and Rejected, each with reasons. A survivorship-biased universe can never be classified Promising.

## 4. Dashboard hosting

- **Static site.** The dashboard is a static site in `site/`. Its data (`site/data/*.json`) is derived from `results/` by `python -m arbbot.cli build-site` and is not committed; research workflows commit only `results/`, and the dashboard artifact and Pages deploy rebuild the data.
- **Standalone artifact.** Every research workflow also uploads `arbbot-dashboard-<run id>` as an artifact. It is one self-contained HTML file with the data embedded. Download it and open it in a browser; it needs no server and no login beyond GitHub's.
- **GitHub Pages.** This repository is private. GitHub Pages for a private repository needs a paid plan, and on most plans a Pages site is publicly readable even when the repository is private. Publishing would make the research results public. Results contain no keys and no raw price files, but they are your private research.
- **Safest free option.** Use the workflow artifact, or open `site/index.html` from a local clone with `python -m http.server -d site`.
- **Enabling Pages.** To publish anyway: open Settings, then Pages, set Source to "GitHub Actions", then run `publish-dashboard`.

## 5. Data notes and limits

- **Provider.** Twelve Data daily bars, with `adjust=all`. Whether `all` includes dividends is checked by a probe and recorded in the data run. Alpaca IEX bars come from one venue, not the consolidated tape, so the comparison is a sanity check and not ground truth.
- **Universes.** `configs/universes/us_largecap.csv`: 139 hand-curated large caps, `industry` = GICS industry. `configs/universes/sp500.csv`: 503 S&P 500 constituents from the public dataset `datasets/s-and-p-500-companies` (`data/constituents.csv`, downloaded 2026-12-12; the dataset's own update date was not verified). Its `industry` column is the GICS **sub-industry**, which is finer than GICS industry, so Pairs groups there are narrower. Neither list is point-in-time. Research on sp500 needs `{"universe":{"filters":{"max_size":600}}}`, because the default cap is 200 stocks.
- **Dual-class universe.** `configs/universes/dual_class.csv`: 21 US companies with two listed share classes (42 symbols). The list was written from general knowledge and is not verified against an exchange listing; a symbol the vendor does not recognise is recorded as unavailable. The `industry` column holds the issuer name, so Pairs discovery only pairs a stock with its own sister class. Share classes that were merged or delisted before 2026 (for example Discovery, ViacomCBS) are missing, so this universe is survivorship-biased too.
- **Survivorship bias.** The universe is current constituents. Delisted names are missing, so all results are survivorship-biased and labelled so.
- **Calendar.** The trading calendar is the consensus of the downloaded symbols, not an exchange calendar.
- **Intraday data.** It is not used. Both strategy documents specify daily signals with next-open execution, and the Basic plan's credit limits make multi-year intraday histories for 100+ symbols impractical.
- **Forward period.** The 2026 forward period only contains data up to the last completed day.
- **Raw data stays out of git.** Raw vendor data (`data/`) is never committed. It lives in the Actions cache, which GitHub evicts after 7 days without use. After eviction, the next run downloads it again.
