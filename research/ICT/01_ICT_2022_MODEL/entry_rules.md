# ICT 2022 Model: entry rules

Labels: **B→A** = reported as ICT's rule by a community source; **C→A** = implemented and attributed to ICT by code; **(D)** = this library's proposal.

## 10. Exact entry conditions

All conditions must hold, in this order.

| # | Condition | Qualitative source | Measurable version (D) |
|---|---|---|---|
| 1 | Bias direction is set before the session | B→A; R2, R5 | `bias(d)` is a causal function of completed daily and 4h bars (`mathematical_definitions.md` M1) |
| 2 | Inside a killzone | B→A; R2, R5, R6 | Bar open time ∈ a configured NY window |
| 3 | A live opposing pool is swept (sell-side for longs) | C→A; R2 requires the first breach | `Sweep↓` with penetration δ and close-back within m bars (`COMMON_DEFINITIONS.md` §3) |
| 4 | Displacement causes an MSS | B→A; R2, R5, R6 | Close beyond swing SH* within M bars of the sweep, with a displacement candle or leg |
| 5 | The displacement leaves an FVG | B→A; R2 | First bullish FVG formed in [sweep, MSS + j] |
| 6 | Entry: limit at the FVG | R2 (FVG edge); R3 (midpoint); R6 (OB/FVG ∩ OTE) | Limit at the FVG's near edge, CE or far edge, configurable. Active from the bar after the FVG is complete. Expires after E bars or at window end. |
| 7 | Minimum R:R satisfied at order time | R2 (3); R5 (3) | (target − entry)/(entry − stop) ≥ RR_min |

## 14. Invalidation rules

- Price closes beyond the sweep extreme before the fill. The setup failed.
- The FVG is invalidated (a close beyond its far edge) before the fill.
- The killzone ends before the fill (R2 fill window: until end of day; R5: until the window ends). This is configurable.
- The target pool is taken before the fill. The R:R basis is gone.

## 15. No-trade conditions

- Outside a killzone.
- No bias, or bias neutral (R2's soft and hard 4h gate).
- Minimum R:R not met.
- High-impact news inside the entry window. This is (D), proposed; no inspected source codes it.
- A trade already taken in this session. R3 allows 1 per killzone; R2 allows one per signal day. This is configurable.
