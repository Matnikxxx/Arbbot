# Unicorn: entry rules

## 10. Entry (bullish)

| # | Condition | Source | Measurable (D) |
|---|---|---|---|
| 1 | Swing low SL₁ then swing high SH₁ (confirmed) | R2 | §1 with lookback k |
| 2 | A sweep below SL₁ ("mandatory raid") | R2 | `Sweep↓` of the SL₁ level |
| 3 | Displacement closes above SH₁ (MSS); a breaker forms | R2 | `MSS↑` relative to SH₁; breaker zone $Z_B$ from the candle(s) at SH₁ (§9) |
| 4 | The displacement leg leaves an FVG $Z_F$ | R2 | §6 |
| 5 | $Z_B\cap Z_F\neq\emptyset$ (adjacency does not count) | R2, W12 | Interval intersection |
| 6 | Limit at the intersection's edge or CE, on the first retrace | R2 | Configurable |

## 14. Invalidation

- A close through the far side of the overlap zone (R2).
- Any retrace after the first. Valid for the first retrace only (R2).
- A close below the sweep low.

## 15. No-trade conditions

- No sweep (R2: "no sweep → no breaker → no Unicorn").
- An empty intersection.
- Minimum R:R not met (D).
