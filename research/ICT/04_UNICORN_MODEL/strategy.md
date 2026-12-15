# ICT Unicorn Model

Sections 10-15 are in `entry_rules.md` and `exit_rules.md`. Sections 2, 19 and 20 are in `sources.md`.

## 1. Overview

A confluence entry: a **breaker block** and a **fair value gap** that occupy overlapping prices. The entry zone is the intersection.

The breaker is created by a sweep followed by a market structure shift. The FVG is created by the displacement through that structure.

Sources: R2 `unicorn.md`; W12; W13 (B→A, C→A).

## 2. Original ICT explanation

LuxAlgo (W12) credits ICT, but gives no video title or date. A TradingView author post claims it was "first introduced in 2022". That is unverified. **No ICT video was inspected.**

## 3. History

Unverified. See §2.

## 4. Market theory

**Narrative (B→A).** Two "PD arrays" at the same price give "two independent reasons for the algorithm to defend the price" (R2's wording of the edge claim).

**Evidence.** None found. Note also that the FVG and the breaker are *not independent*: both are produced by the same displacement leg.

## 5. Concepts

- Swing points (§1)
- Sweep (§3)
- MSS (§7)
- Breaker block (§9)
- FVG (§6)
- Optionally killzones and an inversion FVG. Some scripts require an overlapping same-direction inversion FVG (W13 summary).

## 6. Higher-timeframe analysis

HTF context ("HTF PD array") is a confluence bonus in R2. It is not required.

## 7. Lower-timeframe analysis

1-15m. Detect the breaker, then the FVG within the breaking displacement leg, then their intersection.

## 8. Sessions and times

None are required by the R2 spec. Killzone timing is a "confluence bonus". Configurable (D).

## 9. Bias

Optional, from HTF context. The direction comes from the MSS.

## 16. Bullish example (schematic, hypothetical)

1. Swing low SL₁, then swing high SH₁.
2. Price sweeps below SL₁.
3. A displacement candle closes above SH₁ (the MSS). The last up-candles at SH₁ become the bullish breaker zone.
4. The same leg leaves an FVG whose zone overlaps the breaker zone.
5. Place a limit buy in the overlap. The stop is below the sweep low. The target is the next BSL pool.

## 17. Bearish example (schematic, hypothetical)

The mirror image: SH₁ → SL₁ → sweep above SH₁ → close below SL₁ → bearish breaker and FVG overlap → sell limit in the overlap.

## 18. Invalid example (schematic)

The FVG sits just *below* the breaker zone, adjacent but not overlapping. R2: "FVG merely *near* the breaker doesn't qualify — the zones must intersect". No trade.

## 21. Weaknesses

- Rarer than the plain 2022 sequence, so samples are small.
- The breaker-zone definition (candle body, range, or several candles) changes whether an overlap exists.
- In R1's own trades, *breaker-block* entries alone averaged −0.68R before costs (17 trades). That is weak evidence because the sample is tiny, but it is not supportive.

## 22. Failure conditions

- Retraces that go through the overlap.
- Overlap zones so small that spread consumes them.

## 23. Coding difficulties

- Breaker detection is order-dependent (sweep, then break of the opposite swing).
- Zone definitions.
- Choosing among several FVGs.
- "First retrace only" bookkeeping.

## 24. Objective rules

Once the zone definitions are fixed: the swing sequence, the sweep, the MSS close, the FVG, a non-empty intersection, and the stop.

## 25. Subjective rules

- The breaker zone definition.
- HTF context.
- Target choice.
