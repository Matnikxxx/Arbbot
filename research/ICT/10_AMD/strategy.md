# AMD: Accumulation, Manipulation, Distribution

Sections 10-15 are in `entry_rules.md` and `exit_rules.md`. Sections 2, 19 and 20 are in `sources.md`.

**Relationship to PO3 (folder 07).** The sources treat AMD as another name for Power of Three. R2 lists "AMD, accumulation-manipulation-distribution" as aliases of PO3, and W24 calls the sequence "the AMD model". This library separates them for research only, a **(D) choice**:

| Folder | Focus |
|---|---|
| 07 | The candle-anatomy view relative to the open |
| 10 | The **session-sequence** view: a measurable Asia accumulation range, a London manipulation sweep of that range, and NY distribution |

Their results must not be counted as independent confirmation of each other.

## 1. Overview

1. **Accumulation.** The Asia session forms a consolidation range.
2. **Manipulation.** In London, price runs one side of that range against the day's direction and returns inside.
3. **Distribution.** In NY, price expands the other way toward the draw.

Trade: enter after the manipulation is confirmed, and target distribution.

## 2. Original explanation

Attributed to ICT, and as the same concept as PO3 (W24, R2). **No ICT material was inspected.**

## 3. History

As for PO3. Unverified.

## 4. Market theory

**Narrative (B→A).** As for PO3.

**Evidence.** As for PO3: none specific. A testable proposition: *"conditional on a London sweep of the Asia range with close-back, NY's move is more likely than chance to go the opposite way"*. This can be tested against a null.

## 5. Concepts

- Asia range
- Sweep (§3)
- Killzones (§11)
- MSS (§7)
- FVG (§6)
- Draw (§12)

## 6. Higher-timeframe analysis

Daily bias, which is optional in the pure session-sequence version. The sweep side itself gives a direction (R2: "BSL swept → expect bearish distribution").

## 7. Lower-timeframe analysis

5m for the accumulation and manipulation detection (R2 example: N=12 bars on 5m). 1-5m for entry.

## 8. Sessions and times

| Phase | Window (NY) | Source |
|---|---|---|
| Accumulation | Asia window. R2 `killzones.md`: 19:00-22:00. R2 PO3 spec: "18:00-00:00 UTC per project convention" or the 00:00-02:00 NY opening range. | R2 (inconsistent internally) |
| Manipulation | 02:00-05:00 | R2 |
| Distribution | From 08:30 | R2 |

## 9. Bias

- Pure-sequence version: the bias is set by the manipulation side.
- Filtered version: also requires HTF bias agreement (R2).

These are separate trials.

## 16. Bullish example (schematic, hypothetical)

1. The Asia range is 100.0-100.6.
2. At 03:10 NY, price trades to 99.7 and closes back inside at 03:25.
3. A 5m MSS up leaves an FVG. Buy the retrace.
4. The stop is below 99.7. The target is above 100.6, then PDH. NY extends higher.

## 17. Bearish example (schematic)

The mirror image: London runs above the Asia high and closes back inside. Sell. NY distributes down.

## 18. Invalid example (schematic)

London breaks below the Asia low and keeps going (no close-back within N bars). That is not manipulation, so no AMD trade.

## 21. Weaknesses

- The Asia range definition is ambiguous, even within one repository.
- Its overlap with the Judas, London killzone and PO3 setups means results are not independent.

## 22. Failure conditions

- London breakouts that are real.
- NY reversals of the London move.

## 23. Coding difficulties

- Phase windows across DST (Asia spans midnight NY and the Globex 17:00-18:00 NY break for futures).
- Defining a "consolidation" (an optional maximum range width).

## 24. Objective rules

The windows, the range, the sweep and close-back, and the MSS.

## 25. Subjective rules

- Whether the Asia range "is" accumulation.
- Bias.
