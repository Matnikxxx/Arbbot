# Common definitions: ICT concepts as measurable rules

All ten strategies are built from the same small set of concepts. This file defines each concept once. Each strategy's `mathematical_definitions.md` composes these definitions and does not repeat them.

Every definition is in two parts:

- **Qualitative rule.** The rule as community or coded sources attribute it to ICT. It is labelled B→A or C→A, because no original ICT material was inspected (see `SOURCES.md`).
- **Proposed interpretation (D).** This library's own measurable version, with *configurable* parameters. **None of these parameter values is an ICT rule.** Where a repository uses a value, the repository is cited. That does not make the value official.

## 0. Notation and conventions

| Symbol | Meaning |
|---|---|
| $O_t, H_t, L_t, C_t$ | Open, high, low and close of bar $t$ on the timeframe under discussion. Bar $t$ is *complete* only at its close time. |
| $\tau$ | Minimum price increment (tick or pip) of the instrument. |
| $\mathrm{ATR}_n(t)$ | Average true range over the $n$ bars **ending at $t$** (causal). $TR_t=\max(H_t-L_t,\ |H_t-C_{t-1}|,\ |L_t-C_{t-1}|)$. A simple mean is used unless stated otherwise. R1 uses a 20-bar rolling mean (`backtest.py:23,89`). |
| $B_t=|C_t-O_t|$ | Candle body. |
| $R_t=H_t-L_t$ | Candle range. |
| NY time | Wall-clock time in `America/New_York`, so daylight-saving changes are handled automatically. All session times in this library are NY time unless stated otherwise. |

**Causality rule (applies to everything).** A quantity used to decide at bar $t$ may depend only on bars that are complete at the decision time. A pattern that needs bars after $t$ to be confirmed becomes *known* only when those bars are complete. It must be timestamped at the confirmation bar, not at the bar where it starts.

This is the most common source of look-ahead bias in ICT code; see `REPOSITORY_REVIEW.md` for R4 and R5. R5 states that the open-source `smartmoneyconcepts` v0.0.27 library needed look-ahead fixes (R5 `README.md:104`).

## 1. Swing high and swing low (fractal pivot)

**Qualitative (B→A).** A swing high is a high with lower highs on both sides. A swing low is the mirror image. ICT's "short-term, intermediate-term and long-term" highs are swings of swings (reported in R2 `concepts/ict/market_structure/swing-points.md`).

**Proposed (D).** With a lookback $k$:

$$\text{SH}_k(t) \iff H_t > \max_{1\le j\le k} H_{t-j}\ \wedge\ H_t > \max_{1\le j\le k} H_{t+j}$$

$\text{SL}_k(t)$ is the mirror image using lows.

- **Confirmation time:** $t+k$. The pivot may be used only from bar $t+k$ onward.
- **Parameter:** $k\in\{1,2,3,5\}$. $k=1$ is the three-bar fractal. R2 offers `swing_lookback` 2, 3 or 5; R5's patched library tests swing lengths explicitly (`tests/test_no_lookahead.py:25,127`).
- **Ties:** equal highs do not qualify under the strict inequality. Treat them with Section 4 instead.

## 2. Liquidity pools (buy-side and sell-side liquidity)

**Qualitative (B→A).**

- *Buy-side liquidity* (BSL) is resting buy stops above highs.
- *Sell-side liquidity* (SSL) is resting sell stops below lows.
- Typical pools are previous-day high and low (PDH/PDL), session highs and lows, relative equal highs and lows, and swing highs and lows.

Academic evidence that stop orders cluster beyond salient levels exists for FX (E1, E2). Nothing in E1 or E2 tests ICT's claim that "smart money" targets these pools.

**Proposed (D).** A pool is a price level $P$ with a type and a creation time $t_0$. Candidate types:

| Pool | Level | Known from |
|---|---|---|
| PDH / PDL | High or low of the previous trading day (day boundary defined per instrument; see `MARKETS.md`) | First bar of the new day |
| Asia high / low | High or low of the Asia window. R2 `killzones.md:7` gives 19:00-22:00 NY, "some sources 20:00-00:00". Choose one per configuration. | End of the chosen window |
| Session high / low | High or low of any defined session window | End of that window |
| Swing pool | $H_t$ of a confirmed swing high, or $L_t$ of a swing low (Section 1) | $t+k$ |
| Equal highs / lows | See Section 4 | Second touch, plus confirmation |
| Opening range | High or low of 09:30-10:00 NY (index futures; R2 `model-2022.md`) | 10:00 NY |

A pool is **live** until its first breach (Section 3). R2 requires the sweep to be the pool's *first* breach (`models/ict/model_2022/model-2022.md`).

## 3. Liquidity sweep (stop raid, stop hunt)

**Qualitative (B→A).** Price trades through a pool, taking the resting stops, and then fails to continue: it returns back inside the level.

**Proposed (D).** For a BSL pool at level $P$, live at bar $t$:

$$\text{Sweep}^{\uparrow}(t) \iff H_t \ge P + \delta\ \wedge\ \exists\, s\in[t,\,t+m]:\ C_s < P$$

The SSL case $\text{Sweep}^{\downarrow}$ is the mirror image.

- $\delta$ = minimum penetration. Options: $\delta=\tau$ (any trade-through); $\delta=q\tau$; or $\delta=c\cdot\mathrm{ATR}_n$.
  - R3 uses 3 pips in "strict" mode and describes it as a "real ICT rule" (`strategies/silver_bullet.py:12-18`). No source found supports that value as ICT's.
  - R4 uses $0.25\cdot\mathrm{ATR}$ (`smc_backtest.py:128-131`).
- $m$ = number of bars allowed for the close back inside. $m=0$ requires the same bar to close back inside (R3, R4). $m>0$ allows a later rejection (R1 tracks the extreme until a close back inside; R2's turtle-soup spec uses "N bars").
- **Sweep extreme** $X=\max_{u\in[t,s]} H_u$, where $s$ is the bar that closes back inside. Stops in most implementations are placed relative to $X$.
- **Known at:** bar $s$, the close back inside, not bar $t$.

**Failure case.** If no close back inside occurs within $m$ bars, the event is a **breakout**, not a sweep. The pool is consumed either way.

## 4. Relative equal highs and lows

**Proposed (D).** Two confirmed swing highs at $t_1<t_2$ with $|H_{t_1}-H_{t_2}|\le\epsilon$, and no higher high between them, form an equal-highs pool at $\max(H_{t_1},H_{t_2})$.

- $\epsilon$ is set in ticks or as $c\cdot\mathrm{ATR}$. R2's `eq_tolerance_pts` is a points tolerance.
- Tttiiimmm (R6) uses equal highs and lows as its sweep targets (README "How it trades", step 2).

## 5. Displacement

**Qualitative (B→A).** An aggressive one-directional move with large bodies and small opposing wicks, usually leaving a fair value gap. It is read as "institutional sponsorship" (R2 `concepts/ict/market_structure/displacement/displacement.md`).

ICT gives no numeric threshold that any inspected source quotes.

**Proposed (D), per candle (bullish case):**

$$\text{Disp}^{\uparrow}(t)\iff C_t>O_t\ \wedge\ B_t\ge k_d\cdot\mathrm{ATR}_n(t-1)\ \wedge\ B_t/R_t\ge \rho$$

- Using $\mathrm{ATR}$ up to $t-1$ avoids the candle inflating its own yardstick.
- Implementations use different values. **These are each repository's own choices, not ICT values:**
  - R1: $k_d=1.5$, $\rho=0.70$, $n=20$ (`backtest.py:23-25`).
  - R2 spec: "$k$ = 1.5-2.0 (tunable)", ATR(14).
- **Leg variant:** a run of consecutive same-direction candles whose summed body is at least $k_L\cdot\mathrm{ATR}$, optionally required to leave at least one FVG (R2 `must_leave_fvg`).

## 6. Fair value gap (FVG)

**Qualitative (B→A).** A three-candle imbalance. For a bullish FVG, the high of candle 1 is below the low of candle 3, leaving a price range that only candle 2 traded through.

This definition is consistent across R1, R2, R3, R5 and R6, and across W9 and W10.

**Proposed (D), bullish case** (complete at the close of bar $t$, where candle 3 is bar $t$):

$$\text{FVG}^{\uparrow}(t)\iff L_t > H_{t-2},\qquad \text{zone}=[H_{t-2},\ L_t]$$

The bearish case is $H_t<L_{t-2}$, with zone $[H_t,\ L_{t-2}]$.

- **Minimum size:** $L_t-H_{t-2}\ge g$.
  - R2 project default is $g=0$ ("any gap qualifies"; `pd_arrays/fair_value_gap/fair-value-gap.md:7`).
  - R1 uses $g=0.3\,\mathrm{ATR}$ (`backtest.py:26`).
  - R3 uses 5 pips and labels it "real ICT rules".
- **Consequent encroachment (CE):** the zone midpoint. R3 enters at the midpoint (`strategies/silver_bullet.py:200-205`).
- **Mitigation and invalidation:**
  - *Touched* when price first trades into the zone.
  - *Filled* when price trades through the far edge.
  - *Invalidated* on a close beyond the far edge. An invalidated FVG that price later respects from the other side is an *inversion FVG* (R2 `pd_arrays/inversion_fvg`; R5 `ict/ifvg.py`).

**Common coding error.** R4's docstring states the correct rule, but its code tests `low > low.shift(2)` (`smc_backtest.py:152-153`). That is "higher low than two bars ago", not a gap. See `REPOSITORY_REVIEW.md`.

## 7. Market structure: BOS and MSS / CHoCH

**Qualitative (B→A).**

- A *break of structure* (BOS) is a close beyond the most recent swing in the direction of the trend.
- A *market structure shift* (MSS), also called a change of character (CHoCH), is the first break *against* the prior swing sequence, usually after a sweep and with displacement.

Sources disagree on whether a wick suffices or a body close is needed. They also disagree on which swing counts: the "short-term" swing, or the swing that created the sweep's leg.

**Proposed (D), bullish MSS after an SSL sweep known at bar $s$:**

Let $\text{SH}^*$ be the most recent confirmed swing high that formed before the sweep's low and that is still unbroken. Then:

$$\text{MSS}^{\uparrow}(u)\iff u\in(s,\ s+M]\ \wedge\ C_u > \text{SH}^*\ \wedge\ \text{(optional) a displacement candle or leg occurs in } [s,u]$$

- $M$ = maximum bars from sweep to MSS. R2 calls it `max_bars_sweep_to_mss`.
- **Close or wick:** configurable. A close is the stricter and more common choice in the inspected code (R3 `find_mss`; R6 "confirmed structure reversal").

## 8. Order block (OB)

**Qualitative (B→A).** The last opposite-colour candle before a displacement leg. For a bullish OB, this is the last down-close candle before the rally.

Sources differ on the details:

- R2 requires the OB candle's *body close* to breach a prior swing, and a validation candle to close beyond the OB body (`pd_arrays/order_block/order-block.md:7-9,23-25`).
- Other sources use only "the last down candle".
- The zone is either the body (R2), the full range, or the open-to-low.

**Proposed (D), bullish case.** Given a bullish displacement leg starting at bar $d$:

$$\text{OB}^{\uparrow}=\text{bar } b=\max\{j<d:\ C_j<O_j\}$$

- **Zone:** $[L_b, O_b]$ (range variant) or $[C_b, O_b]$ (body variant), chosen by configuration.
- **Mean threshold:** the zone midpoint.
- **Known at:** confirmation of the displacement leg.
- **Invalidated:** on a close below the zone low.

## 9. Breaker block

**Qualitative (B→A).** An order block that failed. Price closed through it, and it then acts as support or resistance from the other side. In the Unicorn setup, the breaker is the swing structure left by a sweep followed by an MSS (R2 `models/ict/unicorn/unicorn.md`).

**Proposed (D), bullish breaker.** Take the sequence SL₁ → SH₁ → low $< L_{\text{SL}_1}$ (an SSL sweep), then a close $>H_{\text{SH}_1}$ (the MSS). The bullish breaker is the last *up-close* candle (or the candle range) at SH₁ that price has just closed through. Its zone is that candle's range or body, by configuration.

In R1's own trades, breaker-block entries had the worst average result: −0.68R before costs over 17 trades (computed from R1 `trades.csv`; see `REPOSITORY_REVIEW.md`).

## 10. Dealing range, premium and discount, OTE

**Qualitative (B→A).**

- Within a swing range, the area above the 50% level ("equilibrium") is *premium* and the area below it is *discount*. Buy in discount, sell in premium.
- *Optimal trade entry* (OTE) is the 62%-79% retracement band of an impulse leg, with 70.5% as a reference level (W21).
- Some sources treat 62% and 79% as rounded 61.8% and 78.6% (W21).
- R2's OTE spec offers body-to-body anchoring ("ICT convention") or wick-to-wick anchoring as a flag (`entries/optimal_trade_entry/optimal-trade-entry.md`).

**Proposed (D).** For a bullish impulse from low $A$ to high $Z$ (both confirmed swing points), define the retracement price

$$P(f)=Z-f\,(Z-A).$$

| Zone | Retracement band |
|---|---|
| OTE | $f\in[0.62,0.79]$ |
| Discount | $f>0.5$ |
| Premium | $f<0.5$ |

- **Parameters:** the anchors (wick or body) and the band edges (0.62/0.79 or 0.618/0.786).
- **Extension targets** reported by R2 and W22: $Z+0.27(Z-A)$ and $Z+0.62(Z-A)$.

## 11. Sessions and killzones

**Qualitative (B→A).** ICT names intraday windows in NY time. Sources disagree on the exact boundaries:

| Window | R2 `killzones.md` (NY) | R2 model-2022 config | R5 config (ET) | R6 (fixed UTC) | Other |
|---|---|---|---|---|---|
| Asia | 19:00-22:00 ("some sources" 20:00-00:00; `killzones.md:7`) | – | – | 00:00-04:00 UTC | GMT variant 23:00-03:00 (R2 Mmari 2020 notes) |
| London | 02:00-05:00 | 02:00-05:00 | 03:00-05:00 | 07:00-10:00 UTC | 01:00-05:00 in one source (W23); GMT 06:00-10:00 |
| NY AM | 08:30-11:00 (indices), 07:00-10:00 (FX) | 07:00-10:00 | 07:00-11:00 | 12:00-15:00 UTC | GMT 12:00-15:00 |
| London close | 10:00-12:00 | – | – | 15:00-16:30 UTC | GMT 15:00-18:00 |
| NY PM | 13:30-16:00 | 13:30-16:00 | – | – | – |
| Silver Bullet | 03-04, 10-11, 14-15 | – | 03-04, 10-11, 14-15 | – | W2, W3, W4 agree on 10-11 |

**Proposed (D).**

- A killzone is a half-open interval $[a,b)$ of NY clock time, evaluated on each bar's *open* timestamp. Configure it per instrument.
- **Never use fixed UTC offsets.** R6's fixed-UTC windows drift by one hour against NY time for part of every year, because US and European daylight-saving changes happen on different dates.
- R2's analysis file labels its killzones "UTC" while the spec defines them in NY time (`analysis/model-2022-daily-bias-2026-06-13.md`, "By session" table). That is a reporting inconsistency to watch for.

## 12. Draw on liquidity and daily bias

**Qualitative (B→A).** The "draw" is the pool price is expected to reach next. Bias is the expected direction of the day, from higher-timeframe order flow, the draw and premium/discount.

ICT's procedure is discretionary in every source reviewed.

**Proposed (D).** Any bias rule must be a causal function of completed higher-timeframe bars. R2 tested 720 combinations of three such rules (`analysis/model-2022-daily-bias-2026-06-13.md`):

- The best "accuracy" was 54.2% on 35% of days.
- `draw_only` was 49.6%.
- Those figures come from a search across 720 combinations, so the best one is inflated by selection (E4, E5).

Bias rules are **experimental**. Each must be tested against a no-bias baseline.

## 13. Midnight open and other reference opens

**Qualitative (B→A).** The 00:00 NY open is a daily reference price (W23). Others in use are the 08:30 and 09:30 opens, the weekly open, and the new-day and new-week opening gaps (NDOG/NWOG; R6 `ict/opening_gaps.py`).

**Proposed (D).** $P_{00}=O$ of the first bar whose NY open time is at or after 00:00. Bars that open before 00:00 NY never use it.

## 14. Entry and exit simulation conventions (for any future backtest)

These are research-design proposals. **No backtest is run in this phase.**

1. **Limit entry inside a zone.**
   - Fill only if a later bar *trades through* the limit price by at least one tick. A touch is not enough.
   - Never fill on the bar that created the zone.
   - R2 fills on a touch (`backtests/plot_trades.py:69-92`). That is optimistic.
2. **Stop and target in the same bar.**
   - Assume the stop was hit first, unless lower-timeframe or tick data resolves the order.
   - R1, R3, R5 and R6 check the stop first. R2 checks the target first (`plot_trades.py:110-121`), which is optimistic.
3. **Fill bar.** Check the bar that fills the entry against the stop. R2 starts the exit scan at the next bar, which ignores a stop-out on the fill bar.
4. **Costs.** Half-spread on every fill. Commission per side. Slippage on stop exits.
   - Most inspected repositories default these to zero (Section 4 of `REPOSITORY_REVIEW.md`).
   - R6 shows that costs, not signal choice, decide the sign of the result for tight-stop ICT entries.
