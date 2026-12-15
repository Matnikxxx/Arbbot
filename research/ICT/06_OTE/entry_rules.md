# OTE: entry rules

## 10. Entry (long)

| # | Condition | Source | Measurable (D) |
|---|---|---|---|
| 1 | An impulse (displacement) leg from A to Z is identified | R2 | Confirmed swing low A, then confirmed swing high Z, with a displacement criterion on the leg (§5) |
| 2 | The zone is computed | B→A (W21), R2 | $[Z-0.79(Z-A),\ Z-0.62(Z-A)]$ |
| 3 | Entry | R2 | Limit at $Z-0.705(Z-A)$, *or* first touch of the zone plus an LTF CHoCH or FVG reaction (configurable) |
| 4 | *(Grader variant)* | R2, R6 | Only accept FVG or OB entries whose zone intersects the OTE zone. R6 requires this. |

## 14. Invalidation

- Price trades beyond 1.0 (beyond A) before the fill (R2).
- A retracement close past 0.89 (R2: "failed OTE — stand aside").
- Z is exceeded before the fill. The leg extends, so either recompute (configurable) or cancel.

## 15. No-trade conditions

- No qualifying leg.
- Minimum R:R not met at the first extension target.
