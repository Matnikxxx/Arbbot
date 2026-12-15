# ICT Judas Swing

Sections 10-15 are in `entry_rules.md` and `exit_rules.md`. Sections 2, 19 and 20 are in `sources.md`.

## 1. Overview

The Judas Swing is the false move early in a session. Price runs against the day's expected direction, beyond a reference level (the midnight open, the Asia range or the session opening range), takes stops, and then reverses. The reversal is traded after it is confirmed.

It is the "manipulation" step of Power of Three (folder 07) and AMD (folder 10).

Sources: W23; R2 `judas-swing.md` (B→A).

## 2. Original ICT explanation

Attributed to ICT. **No original video was inspected.** R2's spec cites innercircletrader.net, fxnx.com, tradingstrategyguides.com and a set of "2020 forex-era" notes (`strategies/notes/ict-forex-notes-mmari-2020.md` §17). Those notes give "Judas times" of 10:00 and 15:00 GMT. This is unverified.

## 3. History

The name refers to betrayal: the first move "betrays" those who follow it. It is described as part of ICT's forex-era teaching (pre-2022), according to R2's notes. **No date was verified.**

## 4. Market theory

**Narrative (B→A).** At a session open, price is engineered against the true direction to collect liquidity. The Judas extreme often becomes the high or low of the day (R2).

**Evidence.**

- Stop runs beyond levels and their acceleration are documented for FX (E1, E2).
- The claim that the early-session extreme is *often* the day's extreme is checkable but was not measured here.
- How often the extreme would be the day's extreme without any structure (a null rate) is the key baseline. Under a random walk, the day's extremes are disproportionately likely near the start and end of the day (the arcsine law). So "the early extreme becomes the day's extreme" needs comparing with that null.

## 5. Concepts

- Midnight open (§13)
- Asia range / session opening range (§2)
- Sweep (§3)
- MSS (§7)
- FVG (§6)
- Bias (§12)

## 6. Higher-timeframe analysis

The daily bias must be set *before* the session (R2: "bias must be pre-established").

## 7. Lower-timeframe analysis

1-15m bars. A sweep of the reference, a close back across it, then an MSS with displacement in the bias direction.

## 8. Sessions and times

| Variant | Window (NY) | Source |
|---|---|---|
| Classic London | London killzone 02:00-05:00; first 60-90 minutes | R2, W23 |
| NY variant | 09:30-10:00 after the equity open | R2 |
| Wider London | 01:00-05:00 in one source | W23 summary |
| Forex-era times | 10:00 and 15:00 GMT | R2 Mmari notes |

**Session-stop rotation (R2):** London raids Asia's stops; NY raids London's; Asia raids NY's.

## 9. Bias

The Judas move runs *against* the bias:

- Bullish bias: expect a run below the reference, then go long.
- Bearish bias: the mirror image.

## 16. Bullish example (schematic, hypothetical)

1. Bias is bullish.
2. At 02:40 NY, price trades below the Asia low and below the midnight open. It closes back above the midnight open at 03:05.
3. A 5m displacement breaks the 02:30 swing high and leaves an FVG.
4. Buy the retrace. The stop is below the 02:40 low. The target is the Asia high, then PDH.

## 17. Bearish example (schematic, hypothetical)

1. Bias is bearish.
2. After 09:30, price spikes above the opening-range high and the London high, then closes back below.
3. An MSS down leaves an FVG.
4. Sell the retrace. The stop is above the spike. The target is the London low.

## 18. Invalid example (schematic)

1. Price runs below the Asia low and *keeps going*: no close back above the reference within m bars.
2. That is a breakout, not a Judas swing.
3. W23 warns against labelling a continuing breakout a Judas swing without confirmation.

## 21. Weaknesses

- The label is applied in hindsight. Before confirmation, a Judas swing and a genuine breakout look identical.
- It depends entirely on a correct bias.
- The reference level is not unique (midnight open, Asia range or opening range).

## 22. Failure conditions

- Trend days that continue in the early direction.
- Days with no early excursion.
- News-driven opens.

## 23. Coding difficulties

- Choosing the reference.
- Defining "early" in the session.
- Distinguishing a Judas swing from a breakout causally (the close-back rule).
- Asia range definitions differ: R2's killzones file gives 19:00-22:00 NY, while its PO3 spec uses "18:00-00:00 UTC per project convention".

## 24. Objective rules

- The reference levels themselves.
- The sweep with close-back.
- MSS.
- The FVG entry.
- Stop beyond the extreme.

## 25. Subjective rules

- Bias.
- Which reference is "the" Judas level.
- Whether the move was "engineered".
