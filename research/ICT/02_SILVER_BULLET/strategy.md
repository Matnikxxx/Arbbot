# ICT Silver Bullet

Sections 10-15 are in `entry_rules.md` and `exit_rules.md`. Sections 2, 19 and 20 are in `sources.md`. The measurable version is in `mathematical_definitions.md`.

## 1. Strategy overview

A time-boxed FVG entry inside one of three one-hour windows (NY time):

- 03:00-04:00
- 10:00-11:00
- 14:00-15:00

Price is expected to run toward a draw on liquidity. Within the window, a displacement leaves an FVG. The trade enters on the retrace into that FVG and targets the liquidity.

Sources: W2, W3, W4 titles; R2 `silver-bullet.md`; R3; R5 (B→A, C→A).

## 2. Original ICT explanation

Attributed to ICT by every source. **No ICT video was inspected**, so no title or timestamp can be given. W3 describes testing "a video's" rules: "first 5-minute FVG after 10:00", after a run on liquidity.

## 3. History

Community sources treat it as an ICT model from the 2022-2023 period. **This was not verified.** No date from label-A material was obtained.

## 4. Market theory and logic

**Narrative (B→A).** Specific hours have algorithmic "delivery" toward liquidity. A one-hour window limits exposure and over-trading.

**Evidence.** Intraday volatility follows strong daily cycles (E3), so the choice of hour matters for range. No evidence was found that these specific hours have directional predictability.

## 5. Concepts used

- FVG (§6)
- displacement (§5)
- draw on liquidity (§12)
- optionally sweep (§3) and MSS (§7)
- killzones (§11)

## 6. Higher-timeframe analysis

Determine the draw on liquidity (where price is likely to go) before the window. R2 states this explicitly. R1 instead uses the opposite side of the 09:00 hourly range. R3 uses H4 bias.

## 7. Lower-timeframe analysis

1-5m bars inside the window:

| Source | Timeframe |
|---|---|
| W3 | 5m |
| R1 | 1m |
| R3 | M5 |
| R5 | 5m; it found 15m too coarse (only 4 bars per window) |

## 8. Sessions and times

| Source | Windows (NY) |
|---|---|
| W2, W4, R2, R5, R3 "strict" | 03-04, 10-11, 14-15 |
| R1 | 10-11 only, with a reference range of 09:00-09:59 |
| R3 "relaxed" | 03-05, 09-11, 13-15. The author's own "synthetic validation" setting, not ICT. |

**DST.** A search summary notes that the London window shifts against EST between summer and winter. That is why times must be NY wall-clock time (`../COMMON_DEFINITIONS.md` §11).

## 9. Bias

Trade toward the draw on liquidity. Sources disagree on whether an HTF bias filter is required:

- R2: "draw on liquidity" required.
- R3: H4 bias.
- R1: no HTF bias; direction comes from which side of the 9 AM range is swept.

## 16. Bullish example (schematic, hypothetical)

1. At 10:07 NY, price trades below the 09:00 hourly low, then closes back inside.
2. At 10:14, a large up-candle leaves a bullish FVG.
3. At 10:21, price retraces into the FVG. A limit buy fills.
4. The stop is 1 tick below the 10:07 low. The target is the 09:00 hourly high.
5. The planned R:R is at least the configured minimum.

## 17. Bearish example (schematic, hypothetical)

1. Within 14:00-15:00, price runs above the morning session high and fails.
2. A bearish displacement leaves an FVG.
3. Sell on the retrace. The stop is above the run high. The target is the morning low.

## 18. Invalid example (schematic)

An FVG forms at 10:58, and price retraces into it at 11:04.

- Under R5's rule (whole sequence inside the window), there is no trade.
- Under R2's rule (entry window = signal window), there is no trade.

Also invalid: the FVG forms but the target is only 1R away.

## 21. Weaknesses

- About three opportunities a day at most. R1's 5-year 10-11 AM test had only 78 trades.
- R1's own log is −0.087R per trade before costs. The 45-day "+44.4%" video claim is not reproduced (`../REPOSITORY_REVIEW.md` §2.1).
- R5: 7 trades, 0% wins in Jan-Apr 2026 ES.

## 22. Failure conditions

- Trend days that never retrace into the FVG (no fill; R2 reports 24% no-fills in its 2022 model).
- Retraces that go straight through the FVG.
- News at 10:00 (some US releases).

## 23. Coding difficulties

- Whether the sweep and MSS must also occur inside the window.
- Whether the FVG may form before the window.
- Which FVG to use when several form ("first" or "best").
- Order expiry.
- DST.
- Target choice.

## 24. Objective rules

- Window boundaries (once chosen).
- FVG geometry.
- Stop beyond the swing or sweep.
- Fixed R:R minimum.
- One trade per window.

## 25. Subjective rules

- The draw on liquidity.
- "Displacement" strength.
- Whether a prior sweep is required.
- Target selection when several pools exist.
