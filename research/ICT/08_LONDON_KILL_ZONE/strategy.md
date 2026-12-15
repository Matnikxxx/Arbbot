# London Kill Zone

Sections 10-15 are in `entry_rules.md` and `exit_rules.md`. Sections 2, 19 and 20 are in `sources.md`.

## 1. Overview

A killzone is a **time filter**, not an entry pattern. The "London Kill Zone strategy" researched here is:

> Apply ICT's standard entry sequence (sweep → MSS → FVG) only inside the London killzone, with the Asia range and the midnight open as the main pools and references.

This framing is a (D) operational definition. Sources describe the killzone as the window where the "real directional move" or the Judas swing tends to occur (W23, W25, R6 README).

It overlaps heavily with the Judas Swing (folder 03) and the London Silver Bullet window, 03:00-04:00 (folder 02).

## 2. Original explanation

Attributed to ICT. **No ICT video was inspected.**

## 3. History

The FX-era teaching gave windows in GMT. R2's 2020 notes give London 06:00-10:00 GMT, "ideal 07:00-09:00". Later sources state the windows in NY time. **Not verified.**

## 4. Market theory

**Narrative (B→A).** The London open brings European liquidity. It often sets the day's high or low by raiding Asia's range.

**Evidence.**

- Intraday volatility rises at major market opens (E3 documents strong intraday periodicity in FX).
- That supports *higher range*. It is not evidence of a directional edge.

## 5. Concepts

- Killzones (§11)
- Asia range (§2)
- Midnight open (§13)
- Sweep, MSS, FVG

## 6. Higher-timeframe analysis

Daily bias, as in the 2022 model.

## 7. Lower-timeframe analysis

1-15m, using the standard sequence.

## 8. Sessions and times

| Source | London killzone |
|---|---|
| R2 `killzones.md`, model-2022 config | 02:00-05:00 NY |
| R5 | 03:00-05:00 ET |
| W23 | Most cite 02:00-05:00 NY; one gives 01:00-05:00 |
| R6 | 07:00-10:00 **UTC, fixed** (wrong by an hour against NY time for part of each year) |
| R2 Mmari notes | 06:00-10:00 GMT, "ideal 07:00-09:00" |

**Evidence from R2's NQ backtest.** It reports **zero** London-killzone trades in 2022-2025 under its bias-gated configurations (`analysis/model-2022-daily-bias-2026-06-13.md`, finding 6). The killzone may suit FX more than US index futures.

## 9. Bias

As in the 2022 model. The London move is expected *against* the bias first (Judas), then with it.

## 16. Bullish example (schematic, hypothetical)

1. Bias is bullish.
2. At 02:25 NY, price sweeps the Asia low and closes back inside.
3. A 5m MSS up leaves an FVG.
4. Buy the FVG. The stop is below the sweep low. The target is the Asia high, then PDH.

## 17. Bearish example (schematic)

The mirror image: a sweep of the Asia high, then a sell.

## 18. Invalid example (schematic)

An identical pattern at 05:40 NY is outside the window. No trade under this definition.

## 21. Weaknesses

- Few setups on index futures (R2: zero).
- The window boundaries disagree between sources.

## 22. Failure conditions

- London trend days that never retrace.
- European data releases.

## 23. Coding difficulties

- DST: the UK and US change clocks on different dates, so a London-time window and a NY-time window drift relative to each other for a few weeks each year.
- The Asia range definition.

## 24. Objective rules

Once chosen: the window, the pools and the sequence.

## 25. Subjective rules

- Bias.
- The choice of reference pool.
