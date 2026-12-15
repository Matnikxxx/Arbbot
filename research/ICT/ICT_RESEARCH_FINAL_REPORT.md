# ICT research: final report

Research session: 2026-12-15. Scope: research and documentation only. No backtest was run, no trading code was written, and Arbbot's trading engine was not modified.

## 1. What was researched

Ten ICT strategies, each documented in its own folder (five files each):

1. ICT 2022 Mentorship Model
2. Silver Bullet
3. Judas Swing
4. Unicorn
5. Turtle Soup
6. OTE
7. Power of Three
8. London Kill Zone
9. New York AM Kill Zone
10. AMD

Supporting files:

| File | Content |
|---|---|
| `COMMON_DEFINITIONS.md` | Shared concepts as measurable rules |
| `REPOSITORY_REVIEW.md` | Analysis of the six GitHub repositories |
| `MARKETS.md` | Instruments, venues and data needs |
| `RESEARCH_METHODOLOGY.md` | Metrics, validation and source labels |
| `SOURCES.md` | Master source register |
| `ICT_STRATEGY_COMPARISON.md` | Comparison table and overlap analysis |

## 2. Verified sources

**Inspected in full.**

- Six GitHub repositories, R1-R6, at the commits listed in `SOURCES.md`.
- All six exist. All six were read file by file.

**Seen only through search-result summaries.**

- Community and education pages (W-series).
- TradingView script titles.
- Academic papers E1-E6: Osler 2003 and the NY Fed Staff Reports 125 and 150; Andersen and Bollerslev 1997; Bailey and López de Prado 2014; Harvey, Liu and Zhu 2016; Harvey and Liu 2015.
- The CME NQ specification (E7).

**Not inspected (blocked by this session's network policy).**

- YouTube, so no ICT video, episode or timestamp.
- TradingView script code.
- MQL5 Code Base.
- Forex Factory.
- innercircletrader.net.
- Google Scholar, arXiv and SSRN directly.

**Consequence.** No claim in this library is backed by label-A (original ICT) material. Every "ICT rule" is reported second-hand, as B→A or C→A. No peer-reviewed study of any ICT strategy was found.

## 3. GitHub repositories inspected

| Repo | One-line finding |
|---|---|
| R1 hindsight-finance/Silver-Bullet-AM-Session | Genuine 1m NQ backtest, no costs. Its own 78-trade log (2020-2025) averages −0.087R before costs. The video's "+44.4% in 15 trades" is not reproducible. |
| R2 brodenbeck1/ict_trading | The best concept specifications (YAML parameters, community citations). The 2022 model on NQ 2022-2025 lost money (PF 0.73 / 0.77) *despite* optimistic fill rules and no costs. |
| R3 Mintjo/ICT-SMC-Forex | Early-stage EURUSD toolkit. Its committed report has 0 trades. It labels its own pip thresholds "real ICT rules". Ships a synthetic data generator. |
| R4 frankabingale1111/smc-backtest | **Look-ahead** in the H4 bias join. Mis-coded FVG. Inverted sweep direction. No SL/TP. Its README's PF 9.55 should be disregarded. |
| R5 jwaang/auto-ict | Explicit no-look-ahead test suite and a patched `smartmoneyconcepts`. Costs default to zero. The pure ICT modes lost on small samples. Confluence-mode results come after heavy iteration on the same data. |
| R6 Tttiiimmm-code/Trading-bot | The most careful (train/test, costs, t-statistics). ICT 2022-style on crypto 15m: no gross edge (+0.03R, t = 0.6); significant net loss (−0.18R / −0.24R, t ≈ −3). |

## 4. What was learned per strategy

| Strategy | Key learning |
|---|---|
| 2022 Model | A well-defined sequence; every numeric parameter is unspecified in the sources. Three coded tests, none positive net of costs. |
| Silver Bullet | The windows agree across sources (03-04, 10-11, 14-15 NY). The sources disagree on whether a sweep is required, and on the stop and target. The only long real-data log (R1) is slightly negative gross. |
| Judas Swing | A *labelling* concept that is only tradable after a close-back and an MSS. Its "often the day's extreme" claim needs a random-walk null comparison. |
| Unicorn | Breaker ∩ FVG. The two zones come from the same leg, so they are not independent. Specification only, everywhere. |
| Turtle Soup | Two distinct strategies: the classic Connors/Raschke daily rules (objective) and ICT's intraday generalisation. The book was not read. |
| OTE | 62-79% (or 61.8-78.6%) zone; 0.705 sweet spot. Its R:R follows from geometry: about 1.4-1.9 to the stated extensions. Best treated as a filter. |
| Power of Three | Part tautology of candle shape. Needs a causal signal definition, separate from the after-the-fact day labels. |
| London Kill Zone | A filter. Window boundaries disagree. R2 found zero London trades on NQ. |
| NY AM Kill Zone | A filter. 08:30-11:00 (indices) versus 07:00-10:00 (FX). The 08:30 news releases make realistic fills hard. |
| AMD | The same concept as PO3. Its session-sequence version yields a clean conditional-probability hypothesis (`10_AMD/mathematical_definitions.md` M4). |

## 5. Rules that can be converted into objective rules

Each of these needs only a parameter choice (`COMMON_DEFINITIONS.md`):

- FVG geometry
- swing pivots with confirmation lag
- sweep with close-back
- MSS as a close beyond a defined swing
- DST-correct NY killzones
- Silver Bullet windows
- the Asia range, the midnight open and the opening range
- OTE levels for a defined leg
- the classic Turtle Soup rules
- stop beyond the sweep extreme
- minimum-R:R gating
- nearest-opposing-pool targets

## 6. Rules that still need clarification

- Daily bias and draw on liquidity (every model depends on them).
- Displacement strength.
- Which swing defines the MSS.
- Order-block and breaker zone extents.
- Which FVG to use when several form.
- The reference open for PO3.
- The Asia range window.
- Whether the Silver Bullet requires a sweep.
- Classic Turtle Soup exits.
- All window boundaries, against ICT's own statements.

**Each of these needs the ICT original (video and timestamp) before it can be called ICT's rule.**

## 7. Most suitable for future backtesting

This is suitability for a *clean test*, not expected profitability:

1. **Silver Bullet (simple and strict variants)** on index futures. Objective windows, an existing long 1m NQ dataset convention (R1), and simple geometry.
2. **AMD session-sequence hypothesis test** (M4). A conditional-probability test against a null, before any P&L simulation.
3. **Classic Turtle Soup** on daily futures data. Fully objective once the book rules are confirmed. It also gives a non-ICT historical baseline for "failed breakout" logic.
4. **ICT 2022 Model as the parametric family**, implemented once, with 02, 03, 08 and 09 as configurations. All configurations are counted as trials.

## 8. Instruments to use first

**Index futures, NQ/MNQ and ES/MES** (`MARKETS.md`):

- A single exchange tape, so sweeps and pools are objective.
- Explicit tick costs: NQ 0.25 = $5 (E7).
- Most coded ICT research found used them (R1, R2, R5).
- The NY windows are defined around the 09:30 cash open.

**Then EURUSD**, for the FX-era killzones and London setups. Its results depend on the feed; Dukascopy historical ticks are reachable from this environment, subject to licence checks.

**Crypto last.** ICT sessions have no exchange basis in 24/7 markets, and R6 already shows costs dominating at 15m.

## 9. Data required

- 1-minute OHLCV with a time zone, multi-year, covering stressed periods.
- Tick or quote samples for spread by time of day and for intrabar stop-versus-target ordering.
- Futures roll documentation.
- An economic calendar.
- Exchange holiday and early-close calendars.
- Venue fee schedules.
- Licences checked before anything is committed. Arbbot's `data/` directory is git-ignored.

## 10. Main implementation challenges

1. **Look-ahead** from confirmation lags (swings, FVGs, OBs) and from higher-timeframe bar alignment. R4 is the cautionary example; R5's test suite is the model to follow.
2. **Fill realism**: touch versus trade-through, the fill bar, same-bar stop and target (R2's optimistic choices).
3. **Costs relative to tight stops.** R6: a 0.06% round trip ≈ 0.19R.
4. **DST-correct sessions** (R6 uses fixed UTC).
5. **Small samples**: about 15-17 setups per year per window (R1, R2). Power is low.
6. **The multiple-testing burden**: many overlapping variants, plus bias gates (R2: 720 combinations).
7. **Ambiguity of the sources**: no label-A verification yet.

## 11. Recommended next steps (research only)

1. **Close the source gap.**
   - Allow `www.youtube.com` (and optionally `www.tradingview.com`) in a dedicated research environment, or have a person watch the videos.
   - Record the title, URL and timestamp for each rule in every `sources.md` "Open items" table.
   - Re-label confirmed rules from B→A to A.
2. **Pre-register** each test before touching data: one strategy family, fixed configurations, a train/validation/test split, the cost model, and the trial count.
3. **Build an isolated `arbbot/ict/` package** only when the user asks, following `CLAUDE.md` strategy independence. Start with the `COMMON_DEFINITIONS.md` detectors and a no-look-ahead test suite modelled on R5's.
4. **Run descriptive statistics first** (event frequencies against random-walk nulls), then P&L simulation.
5. Obtain *Street Smarts* legitimately to confirm the classic Turtle Soup rules.

## Shortlist for the next phase (no profitability claim)

| Priority | Strategy | Reason |
|---|---|---|
| 1 | Silver Bullet (strict and simple) | Most objective intraday definition; prior coded references |
| 2 | AMD session-sequence hypothesis | Testable as a probability before any P&L |
| 3 | Classic Turtle Soup | Fully objective; a non-ICT baseline for failed breakouts |
| 4 | ICT 2022 family (with 08 and 09 as configurations) | The core sequence that the other models specialise |

**Nothing in this research suggests that any of these strategies is profitable.** Every coded real-data test found was negative or inconclusive after costs.
