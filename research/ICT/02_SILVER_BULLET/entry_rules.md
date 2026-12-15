# Silver Bullet: entry rules

## 10. Entry conditions

| # | Condition | Source | Measurable (D) |
|---|---|---|---|
| 1 | Current time inside an SB window | B→A (W2, W4); R2, R3, R5 | Bar open time ∈ [03:00,04:00) ∪ [10:00,11:00) ∪ [14:00,15:00) NY. Each window can be enabled separately. |
| 2 | Draw on liquidity identified before the window | R2 | Target pool chosen from the live pools at window start (M2) |
| 3 | *(Variant)* A liquidity sweep inside the window | R1, R3, R5 require it. R2 relaxes it. W3 says "run on liquidity first". | `Sweep` per `../COMMON_DEFINITIONS.md` §3 |
| 4 | *(Variant)* An MSS after the sweep | R3, R5 | §7 |
| 5 | Displacement leaving an FVG, formed inside the window | All | First FVG toward the draw that completes inside the window |
| 6 | Limit entry at the FVG | R2 (edge); R3 (CE); R1 (close of the retest candle) | Configurable |

**Variant labels used in this library.**

- **SB-strict:** conditions 1-6 all inside the window.
- **SB-simple:** conditions 1, 2, 5 and 6, as in R2's relaxed reading and W3's "first FVG after 10:00".

These are separate trials.

## 14. Invalidation

- The window ends before the fill. Cancel the order (R5). R2's spec ties the entry window to the signal window.
- A close beyond the FVG's far edge.
- The target is reached before the fill.

## 15. No-trade conditions

- Outside the windows.
- More than one trade already in this window (R2, R3: one per window).
- R:R below the minimum (R1 2.5; R5 2).
- Minimum target distance not met. R2: "at least ~5 handles", an index-specific choice.
