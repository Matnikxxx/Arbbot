# Research methodology

**Scope.** This library is research and documentation only. It contains no backtest, no trading code and no change to Arbbot's trading engine. Nothing here asserts that any ICT strategy is profitable.

## 1. How the research was done

1. **Repositories.** The six named GitHub repositories were cloned and read in full, without executing their code (see `REPOSITORY_REVIEW.md`).
2. **Web sources.** These were located with a web-search tool. Direct access from this session to YouTube, TradingView, MQL5, Forex Factory, innercircletrader.net, Google Scholar, arXiv and SSRN was refused by the session's network policy. **Only search-result summaries of web pages were seen** (see `SOURCES.md`).
3. **Comparing sources.** For each concept, the rule as each source states it was recorded. Disagreements were tabulated, not resolved by preference.
4. **Measurable rules.** Each concept was converted into a measurable rule (`COMMON_DEFINITIONS.md`). The source's qualitative rule is kept separate from this library's configurable interpretation.

### What could not be done, and how to close the gap

| Gap | Why | How to close it |
|---|---|---|
| No ICT video was watched, so there are no timestamps | youtube.com blocked; no transcripts | Allow `www.youtube.com` in the environment, or watch manually. For each strategy, record the video title, URL and timestamp in its `sources.md` "Open items" table. |
| No Pine Script source was read | tradingview.com blocked | Allow the host, or paste open-source scripts into `research/ICT/_inputs/` for review. |
| No MQL5 Code Base or Forex Factory threads were read | Hosts blocked | As above. |
| No academic database was searched directly | Scholar, arXiv and SSRN blocked | Searched through the general web-search tool. No ICT-specific peer-reviewed study was found. |

## 2. Source-quality labels

| Label | Meaning | Used for |
|---|---|---|
| **A** | Original ICT material: videos, mentorship episodes, ICT's own posts | None inspected. Cited only as "identified" (`SOURCES.md` A1-A3). |
| **B** | Community interpretation: blogs, broker education, course notes, forums | W-series sources |
| **C** | Coded implementation: GitHub, Pine Script, MQL5 | R1-R6 (read); W4, W13, W26, W27 (titles only) |
| **D** | This library's own proposed mathematical interpretation | `COMMON_DEFINITIONS.md`; each `mathematical_definitions.md` |
| **E** | Verified empirical evidence | E1-E3 for general market facts. **None for any ICT strategy.** |

**Compound labels.**

- **B→A** means "a community source reports this as ICT's rule".
- **C→A** means "a code base implements this and attributes it to ICT".

These are the strongest attributions available in this library. They are hearsay until someone checks them against label-A material.

**Citation format.**

- Web sources: `[W2]`.
- Repository references: `R2 path/file.md` or `R1 backtest.py:23`. Line numbers refer to the commits listed in `SOURCES.md`.

## 3. Rules about numbers

1. **Never present an invented threshold as an ICT rule.** Every numeric parameter is listed either as:
   - "(D) proposed, configurable", with a suggested range for sensitivity testing; or
   - "used by Rx", meaning that repository's choice.
2. **When a source says a number is ICT's** (for example R3's "real ICT rules: 3 pip sweep, 5 pip FVG"), the claim is recorded *as the source's claim*, with a note that no label-A source was found for it.
3. **Times are NY local time** (`America/New_York`), DST-aware. A fixed UTC offset is wrong for part of each year.
4. **No performance figure is invented.** The only performance numbers quoted are those published by a source, or recomputed from a source's own committed output. Each is labelled as such.

## 4. Metrics to compute in a future backtest phase

To be computed per strategy, per instrument, per session and per timeframe. Never pool them across strategies. Always report net of costs, with gross alongside and labelled gross.

| Metric | Definition | Note |
|---|---|---|
| Number of trades $N$ | Count of filled entries | Report signals, fills and no-fills separately; R2's fill rate was 76%. |
| Win rate | $N_{win}/N$ | Define how break-even exits count. |
| Average R:R | Mean of realised $R_i=\text{P\&L}_i/\text{initial risk}_i$ for winners, and separately for losers | Planned R:R is not realised R:R. |
| Expectancy | $\bar R=\frac1N\sum R_i$, also in currency after costs | The primary metric. Report a 95% CI $\bar R\pm1.96\,s_R/\sqrt N$. |
| Profit factor | $\sum_{R_i>0}R_i\,/\,\lvert\sum_{R_i<0}R_i\rvert$ | Unstable when $N$ is small. |
| Break-even win rate | $p^*=\lvert\bar R_{loss}\rvert/(\bar R_{win}+\lvert\bar R_{loss}\rvert)$ | Compare with the observed win rate. |
| Maximum drawdown | Largest peak-to-trough fall of cumulative equity (in R and %) | Plus drawdown duration. |
| Total and annualised return | At a stated, fixed risk per trade | State the compounding assumption. |
| Monthly performance | Sum of R per calendar month | Count of losing months. |
| Consecutive losses | Longest losing streak; compare with the streak expected at the observed win rate | |
| Average holding time | Entry to exit, median and distribution | Overnight and weekend exposure flags. |
| By session | Asia, London, NY AM, NY PM, Silver Bullet windows | |
| By instrument | Each symbol separately | |
| By timeframe | 1m, 2m, 5m, 15m entry timeframe | Each timeframe counts as a separate trial. |
| Break-even cost | The round-trip cost (ticks or bp) at which $\bar R=0$ | Essential for tight-stop setups. |
| Trial count | Every variant tried | Feeds the deflated Sharpe (E4) and t > 3 hurdles (E5, E6). |

## 5. Why each validation issue matters for ICT strategies

| Issue | Why it matters here |
|---|---|
| **Out-of-sample testing** | ICT setups have many discretionary degrees of freedom. A rule set fitted on a period will look good there by construction. Only data untouched by design decisions tests it. R5's train PF 12.97 became 2 losing trades out of sample. |
| **Walk-forward** | Market regime changes (trend versus range; 2022 bear versus 2023-2025 bull in NQ). Freeze parameters per window and roll forward. Report every window, not the best one. |
| **Look-ahead bias** | Swing points, FVGs, OBs and MSS are all *confirmed after* the bars that define them. Higher-timeframe bars are complete only at their close. R4 leaks a future 4h close into its signal. R5 had to patch a public library for the same class of error. |
| **Survivorship bias** | Less acute than for stocks: futures, FX and major crypto do not delist the way stocks do. It still applies to coin selection (choosing today's large coins), to strategy selection (publishing the variants that worked), and to choosing instruments after seeing which ones looked good. |
| **Spread and commission** | ICT stops sit a few ticks beyond a sweep, so risk per trade is small and costs per trade are a large fraction of R. R6: a 0.06% round trip ≈ 0.19R, about six times the gross edge. |
| **Slippage** | Stop exits during sweeps and news fill worse than the stop price. Limit entries in FVGs fill only if price trades through. Fills at the exact touch are optimistic (R2). |
| **Intrabar execution** | With tight stops and 1-5m bars, stop and target often fall in the same bar. The order inside the bar is unknown without lower-timeframe or tick data. Assuming target-first (R2) inflates results. Resolve the order with finer data, or assume stop-first. |
| **Overfitting** | Each optional filter multiplies the trial count: bias gates, killzone edits, entry types, thresholds, direction filters. R2 searched 720 bias combinations. R5 changed rules after viewing results across 14 experiments. |
| **Statistical significance** | Setups are rare: about 15 per year in R1, about 17 per year in R2. Detecting an expectancy of 0.1R with a per-trade standard deviation of 1.4R at t = 2 needs about $(2\times1.4/0.1)^2\approx 784$ trades. Pool instruments only if the rules are identical, and report per-instrument results too. |

## 6. Conventions for the future backtest phase (proposals, not implemented)

- **Code location.** If ICT research code is ever written, it should live in its own package (for example `arbbot/ict/`) with its own configs and results. That follows the repository's strategy-independence rule (`CLAUDE.md` Section 4). Pairs and Stat Arb rules do not transfer automatically.
- **Timing.** A signal is computed from completed bars only. Orders become active from the next bar. Daily or 4h bias may use only bars that closed before the decision bar.
- **Fill rules.** See `COMMON_DEFINITIONS.md` Section 14.
- **Baselines.** Run each strategy alongside:
  - a random-entry null in the same sessions, with the same stop and target geometry;
  - the same strategy with the ICT filters removed, one at a time.
- **Data.** 1-minute bars at minimum. Tick or quote data for spread modelling and for intrabar ordering. Documented roll method for futures. See `MARKETS.md`.
