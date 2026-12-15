# New York AM Kill Zone

Sections 10-15 are in `entry_rules.md` and `exit_rules.md`. Sections 2, 19 and 20 are in `sources.md`.

## 1. Overview

A time filter for the standard entry sequence during the New York morning. The pools are the London session high and low, the overnight session, the 09:30 opening range, and PDH/PDL.

As with folder 08, the "strategy" is a (D) operational definition: the core sequence restricted to this window. It overlaps with the NY AM Silver Bullet window (10:00-11:00, folder 02) and the NY Judas variant (09:30-10:00, folder 03).

## 2. Original explanation

Attributed to ICT. **No ICT video was inspected.**

## 3. History

- FX-era notes give 12:00-15:00 GMT (R2 Mmari notes).
- Index-focused sources give 08:30-11:00 NY.
- **Not verified.**

## 4. Market theory

**Narrative (B→A).** NY brings the US data releases (08:30) and the equity open (09:30). The London move is either continued or reversed.

**Evidence.** Volatility around the US open and data releases is well documented in general (E3). No directional evidence was found.

## 5. Concepts

- Killzones (§11)
- London H/L and ONS H/L pools (§2)
- Opening range (§2)
- The standard sequence

## 6. Higher-timeframe analysis

Daily bias, as in the 2022 model.

## 7. Lower-timeframe analysis

1-5m.

## 8. Sessions and times

| Source | NY AM killzone |
|---|---|
| R2 `killzones.md` | 08:30-11:00 for indices; 07:00-10:00 for forex |
| R2 model-2022 config | 07:00-10:00 |
| R5 | 07:00-11:00 ET |
| R6 | 12:00-15:00 UTC, fixed |
| R2 Mmari notes | 12:00-15:00 GMT |

R2's NQ analysis (`analysis/model-2022-daily-bias-2026-06-13.md`) reports for NY AM:

- 11 trades, 9.1% wins, −131.5 points;
- longs 0 of 7.

It then proposes removing NY AM longs. That is an in-sample, small-sample observation and is not adopted here.

## 9. Bias

As in the 2022 model.

## 16. Bullish example (schematic, hypothetical)

1. Bias is bullish.
2. At 09:42 NY, price sweeps the London low and closes back above it.
3. A 2m MSS leaves an FVG. Buy the retrace.
4. The stop is below the 09:42 low. The target is the overnight high.

## 17. Bearish example (schematic)

The mirror image at the London high.

## 18. Invalid example (schematic)

A sweep at 08:30:00 exactly on a data release, with a 40-point spike and no orderly close back. The proposed news filter blocks it (D).

## 21. Weaknesses

- Small samples.
- The window boundaries disagree, by up to an hour and a half.
- The data release at 08:30 makes fills unrealistic without tick data.

## 22. Failure conditions

- Trend days.
- News whipsaws.

## 23. Coding difficulties

- Index (08:30-11:00) and forex (07:00-10:00) definitions differ.
- The equity open at 09:30 creates gap-like moves in futures.
- DST.

## 24. Objective rules

The window, the pools and the sequence.

## 25. Subjective rules

- Bias.
- Which pool "matters".
