# Implementation analysis: six GitHub repositories

All six repositories named in the research brief exist. Each was cloned (`git clone --depth 1`) on 2026-12-15 and read: source code, documentation and committed outputs. Commit hashes are in `SOURCES.md`.

**Safety rule.** None of their code was executed. Committed data files were read only with an isolated Python interpreter (`python3 -I`).

**What "reproduced" means here.** No repository's backtest was re-run, because this phase forbids backtesting. Where a repository commits its own trade log, its summary numbers were recomputed *from that log* and compared with its claims. That is an arithmetic check of the repository's own output. It is not an independent test of the strategy.

## 1. Summary table

| | R1 hindsight-finance | R2 brodenbeck1 | R3 Mintjo | R4 frankabingale1111 | R5 jwaang | R6 Tttiiimmm-code |
|---|---|---|---|---|---|---|
| Language | Python | Python | Python | Python (vectorbt) | Python | Python |
| Strategies | Silver Bullet (NY AM only) | 2022 Model (implemented); Sniper (implemented); Silver Bullet, Unicorn, Turtle Soup, Judas, OTE, PO3 (specification only) | Silver Bullet | Generic "sweep + FVG" score | Confluence score; 2022 Model; Silver Bullet | Simplified 2022 Model; also trend and divergence strategies |
| Market | NQ futures | ES, NQ, YM futures | EURUSD | XAUUSD, BTC | ES / MES futures | 8-10 crypto perpetuals |
| Timeframe | 1m entries; 9 AM hourly range | 2m default (1-5m); daily and 4h bias | M5 with H4 bias | H1 with H4 bias | 1m data resampled to 1, 5 or 15m | 15m (ICT); 4h (trend) |
| Data | `nq_1m.parquet` committed: 1,850,335 bars, 2020-08-31 to 2025-11-21. Vendor and roll method not stated. | Databento continuous contracts (git-ignored, not in repo) | MT5 export or **synthetic generator** (`data/generate_sample_data.py`) | yfinance H1, about 730 days (not in repo) | Databento and IBKR downloads (not in repo) | ccxt exchange history (not in repo) |
| Genuine bar-by-bar backtest? | Yes | Yes | Yes | Vectorized signals only. SL/TP listed as roadmap items. | Yes | Yes |
| Tests | None | 2 smoke tests | `test_indicators.py`, `test_killzones.py` | None | `test_no_lookahead.py` (about 28 tests) and others | 30+ test files, including costs, data sanity and trailing stops |
| Look-ahead found | None obvious | None obvious in signals | None obvious | **Yes**: H4 bias join (Section 2.4) | Addressed explicitly; patched library | Addressed explicitly |
| Same-bar stop and target | Stop first (conservative) | **Target first (optimistic)** | Stop first | Not applicable | Stop first | Stop first |
| Costs | **None** | **None** | **None** | 1 bp fee + 2 bp slippage | Spread and slippage **default 0** | Maker 0.02%, taker 0.05%, stop slippage 0.02% (reported both with and without) |
| Published results | Video claim: 15 trades, +44.4% | NQ 2022-2025: net losing (PF 0.73 / 0.77) | Committed report: **0 trades** | README table: PF up to 9.55 | Many short runs; mixed | ICT: no edge gross, significant loss net |
| Results reproducible here? | Video: no. Repo trade log: yes, and it contradicts the claim. | No (data not committed) | Not applicable | No (data not committed). Numbers implausible given the look-ahead. | No (data not committed) | No (data not committed) |
| Activity | 1 head commit inspected, 2026-05 | Active, 2026-06 | 2026-06; French comments; demo-account oriented | Single commit, 2026-08 ("open-source core") | 2026-04; paper broker only | Active to 2026-09; numbered PRs |

## 2. Per-repository findings

### 2.1 R1 hindsight-finance/Silver-Bullet-AM-Session

**Rules source.**

- `strategy.md:3` names the source: "YouTube back-testing walkthrough with FX Replay". This is a community interpretation (C→B), not ICT's own rules.
- The setup:
  1. Range = high and low of the 9:00-9:59 ET hourly candle.
  2. Trade window 10:00-10:59 ET, on 1m bars.
  3. Sweep of the range, then a close back inside, then a displacement candle.
  4. Entry on the earliest FVG, order block or breaker block retest.

**Parameters (the repository's own choices, not ICT's).**

- `ATR_PERIOD=20` (causal rolling mean, `backtest.py:23,89`).
- Displacement body > 1.5 × ATR and body/range ≥ 0.70 (`:24-25`).
- FVG gap ≥ 0.3 × ATR (`:26`).
- Risk 1% (`:27`). `MIN_RR=2.5` (`:29`).
- Stop = sweep extreme ± 1 tick (`:439-442`).
- Target = opposite side of the 9 AM range.
- Break-even move at 3R.

**Execution.**

- Entry at the close of the retest candle.
- Exit scan starts at the bar after entry.
- Within a bar the stop is checked before the target.
- Open trades are closed at the last bar of the day.
- No commission, spread or slippage anywhere in the code.

**Look-ahead review.** The sweep extreme is tracked forward until the close back inside, and entries come after that. No look-ahead was found. The risk that remains is that the vendor and roll method of the committed NQ data are not documented.

**Published statistic and check.**

- `strategy.md:84-94` reports, from the video's FX Replay test over about 45 days: 15 trades and +44.4% total return. This cannot be reproduced: the FX Replay data and trade list are not available.
- The repository's own `trades.csv`, recomputed:

| Measure | Value |
|---|---|
| Trades | 78, from 2020-09 to 2025-11 |
| Mean | −0.087R per trade |
| Total | −6.75R |
| Win rate | 21.8% (10.3% break-even exits) |
| Median risk | 21.9 NQ points |
| FVG entries | 46 trades, +0.04R mean |
| Order-block entries | 15 trades, +0.18R mean |
| Breaker-block entries | 17 trades, −0.68R mean |

All of these are **before costs**. With a median risk of about 22 points, a 1-tick round-trip slippage plus commission would cost roughly 0.02-0.05R per trade; this is an estimate, not a measurement.

**Conclusion.** The repository's own five-year output contradicts the 45-day video claim. 78 trades in five years is about 15 per year, which is too few to establish anything statistically.

### 2.2 R2 brodenbeck1/ict_trading

**Structure.**

- Concept specifications: `concepts/ict/**.md`, markdown with YAML front-matter parameters.
- Model specifications: `models/ict/*/*.md`.
- Implemented and backtested: the 2022 Model (`models/ict/model_2022/model_2022.py`, 527 lines) and the Sniper model.
- Specification only: Silver Bullet, Unicorn, Turtle Soup, Judas Swing, Three Indians.
- The specifications cite community sites (innercircletrader.net, tradingfinder.com, fxopen.com, howtotrade.com, luxalgo.com, fluxcharts.com, arongroups.co) and an "ICT forex notes (Mmari 2020)" file. They do not cite ICT videos with timestamps. Their content is therefore B-level, attributed to ICT.

**The 2022 Model as specified (`model-2022.md`).**

- Bias = order flow plus draw on liquidity, used as a gate. Premium/discount is logged only.
- Pools:
  - PDH/PDL
  - prior-day Chicago session 09:15-12:00 NY
  - overnight session 05:00-09:15
  - opening range 09:30-10:00
  - same-day Chicago session
  - relative equal highs and lows
- The sweep must be the pool's first breach, inside a killzone.
- Then an MSS with displacement leaving an FVG on 1-5m (2m default). Limit entry in the FVG.
- Stop beyond the swept extreme, capped at 20 points.
- Target the opposing live pool. Minimum R:R 3.

**Execution (`backtests/plot_trades.py:69-135`).**

- The limit fills on a **touch** (`low <= entry`).
- The exit scan starts at the bar *after* the fill, so a stop-out on the fill bar is missed.
- Within a bar the **target is tested before the stop**.
- No costs: P&L = points × $20 (`fvg_sweep_backtest.py:48,299`).
- All three choices bias results upward.

**Published results** (`analysis/model-2022-daily-bias-2026-06-13.md`; NQ, 2022-01-01 to 2025-11-17, 1 contract):

| Config | Fills | Win% | PF | Total | Max DD |
|---|---|---|---|---|---|
| `bias_4h_soft` | 65 | 15.4% | 0.73 | −243.8 pts (−$4,875) | −$7,375 |
| `bias_4h_hard` | 57 | 15.8% | 0.77 | −180.5 pts (−$3,610) | −$6,405 |

- The authors themselves note that break-even at a 3.64 average R:R needs a 21.6% win rate.
- Despite the optimistic fills, the model lost money.
- The analysis then recommends changes found by looking at the same results ("add 10:00-13:30 UTC killzone", "disable NY AM longs"). That is in-sample snooping.
- The bias study searched 720 parameter-and-gate combinations. The best accuracy, 54.2%, is not corrected for selection.
- The analysis tables label killzones "UTC" while the specification defines them in NY time. This is inconsistent.

**Not reproducible here.** The Databento data is git-ignored.

### 2.3 R3 Mintjo/ICT-SMC-Forex

**Strategy.** Silver Bullet on EURUSD M5 with H4 bias (`strategies/silver_bullet.py`, 295 lines).

- Sweep: low ≤ swing low − `MIN_SWEEP_PIPS`, and the same bar closes back above (`:125-130`).
- MSS: a close beyond the pre-window range extreme (`:137-144`).
- First FVG after the MSS, then entry at the FVG midpoint within 12 bars (`:38,200-205`).
- Stop = **swept level** ± 2 pips (`:224-228`).
- Target = 2R (`:34`).

**Rules presented as ICT's.**

- The code calls 3-pip sweeps, 5-pip FVGs, 1-hour killzones and one trade per killzone "the real ICT Silver Bullet rules" (`:12-18`; CLI help in `backtest/silver_bullet_backtest.py:276`).
- No inspected source gives pip thresholds as ICT rules. These are the author's choices.
- A "relaxed" mode (`:22-24`) widens the killzones to 3-5, 9-11 and 13-15 and halves the thresholds, "for synthetic validation".

**Stop placement detail.** The stop is placed at the *swing level* ± 2 pips, not at the sweep's wick extreme. The sweep is defined as at least 3 pips beyond the swing level. So the stop sits *inside* the sweep wick, closer than most descriptions place it.

**Execution and data.**

- The stop is checked before the target (`:185-192`). No costs.
- `data/generate_sample_data.py` generates "realistic synthetic EUR/USD M5 OHLCV data". Results on that data are not market evidence.

**Published results.**

- `results/backtest_report.html` shows **0 total trades**, and `results/trades_log.csv` is empty.
- There is no performance claim to reproduce.
- The repository is an early-stage toolkit oriented to live MT5 demo analysis.

### 2.4 R4 frankabingale1111/smc-backtest

**Strategy.** A score built from H4 bias (close versus 20-period H4 SMA), a prior-day high/low sweep and an FVG, run on H1 data from yfinance with vectorbt.

**Defects found by reading the code:**

1. **Look-ahead in the H4 bias.**
   - `df.resample("4h")` labels each H4 bar by its start time but stores its *last* close (`smc_backtest.py:87-91`).
   - `df.join(h4[["bias"]].ffill())` (`:92`) gives the H1 bar at the start of each 4-hour block a bias computed from a close up to 3 hours in the future.
   - The ffill then carries that value forward.
2. **The FVG is mis-coded.**
   - The docstring says "candle i low > candle i-2 high" (`:141-142`).
   - The code tests `low > low.shift(2)` (`:152`), which is true for any rising sequence.
3. **Sweep direction is inverted relative to ICT.**
   - A wick above the prior-day high that closes back below is a *buy-side* sweep. ICT descriptions read it as bearish.
   - R4 adds it to the **bullish** score (`:127-128,180-181`).
4. **No stop-loss or target.**
   - `from_signals` is called with entries and exits only (`:226-243`).
   - "SL = beyond sweep wick, TP = 1:2" is an unchecked roadmap item in the README.
   - The README introduction nevertheless describes "proper stop-loss ... and risk:reward" management.

**Costs.** 1 bp fee plus 2 bp slippage (`:241-242`).

**Published results.**

- The README threshold table shows PF 9.55, Sharpe 7.23 and 71.4% win rate over 378 trades.
- Given defects 1 and 2, these figures **should not be treated as evidence**.
- They cannot be reproduced here: no data is committed and no code is run.

### 2.5 R5 jwaang/auto-ict

**Scope.** "ICT Paper Trading Simulator" on ES/MES through IBKR paper accounts (README). Three modes: a confluence score with 17 weighted factors, the 2022 Model (sweep → CHoCH → FVG, killzones London 3-5 ET and NY 7-11 ET, minimum R:R 3), and Silver Bullet (three 1-hour windows, the whole sequence inside the window, minimum R:R 2).

**Look-ahead handling.**

- The README states that it vendors `smartmoneyconcepts` v0.0.27 "with look-ahead bias fixes" (`README.md:104`).
- `tests/test_no_lookahead.py` covers:
  - swings not reported in the last `swing_length` bars
  - incremental stability
  - FVG signals shifted to the confirmation bar
  - BOS/CHoCH not back-dated
  - order blocks not using future indices
  - windowed data excluding the future
- This is the most explicit look-ahead testing among the six repositories.

**Execution.**

- The stop is checked before the target (`trading/positions.py:139-150`).
- Half-spread on entry and slippage on exits are supported, **but `SPREAD_POINTS = 0.0` and `SLIPPAGE_POINTS = 0.0` by default** (`config.py:144-145`). The comments suggest 0.50 and 0.25 for ES.
- The results log marks several runs "spread/slippage OFF".

**Published results** (`docs/BACKTEST-RESULTS-LOG.md`, 14 experiments). **Pure ICT modes:**

| Run | Period | Trades | Win rate | Net result |
|---|---|---|---|---|
| ICT 2022, 5m | 2026-01 to 2026-04 | 13 | 0% | −$10,324 |
| Silver Bullet, 5m | 2026-01 to 2026-04 | 7 | 0% | −$4,051 |
| ICT 2022, 5m | 2026-03-08 to 2026-04-06 | 6 | 17% | −$4,112 |
| Silver Bullet, 5m | 2026-03-08 to 2026-04-06 | 4 | 50% | −$893 |

**Confluence mode:**

- Experiment 9: train PF 12.97 on 54 trades; test 2 trades, −$1,990.
- Experiment 11: test PF 1.68 on 53 trades.
- That test result came after many configuration changes made in response to earlier results (killzones removed, standalone FVG and OB filtered, OTE required). Several of the 14 experiments used overlapping data.
- The "test" sets were therefore re-used for design decisions. This is the data snooping the methodology file warns against.

**Not reproducible here.** The data is not committed.

### 2.6 R6 Tttiiimmm-code/Trading-bot

**Strategy.** A simplified 2022 Model on crypto at 15m:

1. Killzone.
2. Equal-highs or equal-lows sweep.
3. CHoCH.
4. Order block or FVG zone from the displacement leg.
5. OTE overlap at 61.8-79%.
6. Stop beyond the swept liquidity; target the next real pool, with a minimum R:R floor.

The README calls it "a simplified version".

**Timing.**

- The signal is generated on a window ending at bar *i*. The pending limit order can fill from bar *i+1*.
- Order expiry is exact (`ict_bot/backtest/engine.py:75-99`).
- The stop is checked before the target, and trailing updates use only the bar's prior state (`ict_bot/execution/paper.py:85-111`).

**Weakness.** Killzones are **fixed UTC** windows with no daylight-saving handling (`ict_bot/ict/killzones.py:1-37`).

**Published results** (README "What the backtests actually show"):

- About 2 years of 15m data on 8 coins, with a chronological train/test split and variants chosen on train only.

| | Trades (train / test) | Mean per trade | t |
|---|---|---|---|
| Before costs | 719 / 372 | +0.03R / +0.01R | 0.6 / 0.2 |
| After maker 0.02%, taker 0.05%, stop slippage 0.02% | 719 / 372 | −0.18R / −0.24R | −3.2 / −3.1 |

- The README's own explanation: the median stop is 0.308% of price, so a 0.06% round trip costs about 0.19R.
- It also reports that a fixed 2R target raised the win rate from 19% to about 35%, but still not enough to clear costs.
- It explicitly says this does **not** prove that ICT doesn't work.

**Assessment.** This is the most methodologically careful repository of the six. It cannot be reproduced here because the data is not committed.

## 3. Comparison of implementations

| Rule element | R1 | R2 (2022) | R3 | R5 (2022 / SB) | R6 |
|---|---|---|---|---|---|
| Pool swept | 9 AM hourly range | PDH/PDL, sessions, opening range, equal highs/lows; first breach only | Pre-window swing level | smartmoneyconcepts liquidity | Equal highs/lows |
| Sweep close-back | Close back inside (tracked) | Yes | Same bar | Library-defined | Yes |
| MSS | Displacement candle required | MSS plus displacement leaving FVG | Close beyond pre-window extreme | CHoCH | CHoCH |
| Displacement threshold | 1.5 ATR, body ratio 0.70 | Spec says 1.5-2.0 ATR, tunable | None | Custom detector | Leg-based |
| Entry zone | First of FVG / OB / BB | FVG limit | FVG midpoint | FVG retracement | OB/FVG ∩ OTE |
| Stop | Sweep extreme ± 1 tick | Swept extreme, capped at 20 points | Swing level ± 2 pips | Per-asset sizing | Beyond the swept liquidity |
| Target | Opposite side of range; min 2.5R | Opposing pool; min 3R | Fixed 2R | Min 3R (2022) / 2R (SB) | Next pool; min floor |
| Session handling | ET | NY, DST-safe | NY converted from UTC | ET | Fixed UTC (no DST) |

**Where they agree.** The core sequence sweep → structure shift with displacement → FVG (or OB) retrace entry → stop beyond the sweep → target the opposing liquidity. That this sequence is the core of ICT's intraday models is reported consistently across the community sources too.

**Where they disagree.** Every numeric choice: penetration, displacement size, FVG minimum, swing lookback, window boundaries, stop buffer, target rule, minimum R:R. That disagreement is expected, because the inspected sources give no official numbers.

## 4. What the coded evidence suggests (not a profitability verdict)

Four repositories committed or published real-data results for the pure ICT intraday sequence: R1, R2, R5 (ICT 2022 and Silver Bullet modes) and R6.

- None shows a positive net-of-cost expectancy that survived a clean hold-out.
- R6, the cleanest test, finds no gross edge and a statistically significant net loss on crypto at 15m.
- R2 finds a gross loss on NQ despite optimistic fills.
- R1's own log is slightly negative before costs.
- R5's ICT modes lost on small samples.

These are different, imperfect implementations on few markets and short windows. They do **not** show that ICT concepts lack an edge. They do show that **any** claim of an edge needs a carefully specified, cost-inclusive, out-of-sample test, and that tight-stop entries make costs decisive.
