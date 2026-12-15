# Optimal Trade Entry (OTE)

Sections 10-15 are in `entry_rules.md` and `exit_rules.md`. Sections 2, 19 and 20 are in `sources.md`.

## 1. Overview

OTE is an entry *zone*: the 62%-79% Fibonacci retracement of an impulse leg, with 70.5% as the reference "sweet spot". It is used in two ways (R2):

- as a standalone retracement entry in a trend;
- as a grader of FVG and OB entries (an entry inside the OTE is preferred).

## 2. Original explanation

Attributed to ICT across all sources. **No ICT material was inspected.**

- User-uploaded notes (W22, not opened) are summarised as listing 70.5% as "OTE" and −27% and −62% extensions as targets.
- R2 cites innercircletrader.net for "ICT fib settings (70.5%, std dev)".

## 3. History

Described as part of ICT's pre-2022 core teaching. **Not verified.**

## 4. Market theory

**Narrative (B→A).** After displacement, a retracement deep enough to be "discount" (for longs) but not so deep that it breaks the leg's structure offers the best price.

**Evidence.** No study was found showing that 62-79% retracements outperform other depths. Fibonacci ratios have no established theoretical basis in price formation.

## 5. Concepts

- Swing points (§1)
- Displacement leg (§5)
- Premium/discount and OTE (§10)
- Optionally FVG and OB

## 6. Higher-timeframe analysis

The leg is anchored on the timeframe in use. HTF bias is optional.

## 7. Lower-timeframe analysis

The entry trigger is either:

- a limit at 0.705; or
- the first touch of the zone with LTF confirmation, a CHoCH or FVG reaction (R2).

## 8. Sessions and times

No session restriction is required by the sources. Killzones are optional (D).

## 9. Bias

The direction of the impulse leg.

## 16. Bullish example (schematic, hypothetical)

1. A displacement leg runs from A = 100.0 to Z = 110.0 (arbitrary units).
2. The OTE zone is 110 − 0.79 × 10 = 102.1 to 110 − 0.62 × 10 = 103.8. The 0.705 level is 102.95.
3. A limit buy is placed at 102.95. The stop is below 100.0.
4. Targets are the extensions 110 + 0.27 × 10 = 112.7 and 110 + 0.62 × 10 = 116.2.

## 17. Bearish example (schematic)

The mirror image on a down leg.

## 18. Invalid example (schematic)

1. Price retraces to the 0.92 level before reaching 0.705.
2. R2: a retracement "closing past 0.89" is a failed OTE, so stand aside.
3. Alternatively, price trades beyond 1.0 (the leg origin) before the fill.

## 21. Weaknesses

- The result depends on the anchor choice (wick versus body) and on which swing defines the leg.
- Many legs qualify, so selection bias is easy.
- Different settings (0.618/0.786 versus 0.62/0.79) are near-identical in practice (W21), so they are not a meaningful parameter.

## 22. Failure conditions

- Strong trends that retrace less than 0.62 (no fill).
- Reversals that run through 1.0.

## 23. Coding difficulties

- Leg definition (which swing low and high, confirmed when).
- Recomputing the zone as the leg extends.
- Anchor convention.

## 24. Objective rules

Once the leg and the anchors are fixed: the zone levels, the invalidation levels and the extension targets.

## 25. Subjective rules

- Which leg "counts".
- Confirmation on lower timeframes.
