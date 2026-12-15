# Power of Three (PO3)

Sections 10-15 are in `entry_rules.md` and `exit_rules.md`. Sections 2, 19 and 20 are in `sources.md`.

**Relationship to AMD (folder 10).** Every source seen treats "Power of Three" and "AMD" (accumulation-manipulation-distribution) as one concept; R2 lists AMD as an alias of PO3. This library splits them for research purposes only. This is a **(D) organisational choice**, not a source distinction:

| Folder | Focus |
|---|---|
| 07 PO3 | The **candle-anatomy** view: how a single daily (or weekly) candle forms relative to its **open** |
| 10 AMD | The **session-sequence** view: Asia range, then London manipulation, then NY distribution |

## 1. Overview

ICT describes every candle as built in three phases (B→A):

1. **Accumulation** around the open.
2. **Manipulation**: a move against the eventual direction. For a bullish daily candle, this is a dip below the open that forms the low.
3. **Distribution**: expansion to the close in the true direction.

The trading idea: on a day with bullish bias, buy *below the daily open* during the manipulation phase, and target the expansion.

## 2. Original explanation

Attributed to Michael J. Huddleston (ICT) by W24 and R2. **No ICT material was inspected.**

## 3. History

Described as a long-standing ICT concept, pre-2022. The "20% open/close" anatomy rule comes from R2's "2020 forex-era notes". **Not verified.**

## 4. Market theory

**Narrative (B→A).** Institutions accumulate, push price the wrong way to collect liquidity, then deliver the true move.

**Evidence and a caution.** On any up-close day, the low is below the open by definition unless the open is the low. So "bullish candles dip below the open first" is partly a *tautology of candle shape*. The tradable question is whether bias plus a below-open entry has positive expectancy. That was not tested here.

## 5. Concepts

- The daily open. ICT sources use the midnight NY open (§13); R2 also uses other opens.
- Bias (§12)
- Sweep (§3)
- MSS (§7)
- Range position: open and close in the outer portion of the range

## 6. Higher-timeframe analysis

Daily and weekly bias determine the expected candle colour.

## 7. Lower-timeframe analysis

During manipulation, look for a sweep below the open (or below the accumulation range) and an MSS back up.

## 8. Sessions

R2 maps the phases to sessions (front-matter):

| Phase | Window |
|---|---|
| Accumulation | Asia session / pre-London |
| Manipulation | London killzone 02:00-05:00 NY, or NY pre-market on index-only days |
| Distribution | NY from 08:30 |

## 9. Bias

Required. The manipulation is against the bias. R2: "BSL swept → expect bearish distribution; SSL swept → expect bullish distribution (conditional on HTF bias agreeing)".

## 16. Bullish example (schematic, hypothetical)

1. Bias is bullish.
2. The midnight open is 100.
3. During London, price trades to 99.4, below the Asia low, then closes back above 100.
4. An MSS on 5m. Buy the FVG retrace at 99.8. The stop is below 99.4.
5. The target is the PDH. The day closes near its high.
6. Anatomy: the open sits in the lower 20% of the day's range; the close is in the upper 20%.

## 17. Bearish example (schematic)

The mirror image: a run above the open and the Asia high, then distribution down.

## 18. Invalid example (schematic)

1. The bias is bullish, but price never trades below the open; it rallies straight away.
2. There is no manipulation phase, so no PO3 entry.
3. Alternatively, price trades below the open and never reclaims it.

## 21. Weaknesses

- The outcome label (open and close position in the day's range) is known only at the close.
- The tautology risk (§4).
- Fully dependent on bias accuracy.

## 22. Failure conditions

- Days whose real move is in the manipulation direction.
- Range days.

## 23. Coding difficulties

- Which open to use (midnight, 08:30, 09:30, or the Globex 18:00 open).
- Defining the accumulation range.
- Any label must not be used as a signal.

## 24. Objective rules

- The open levels.
- The excursion below the open.
- The close back above it.
- The range-position labels (after the fact).

## 25. Subjective rules

- Bias.
- Phase boundaries.
