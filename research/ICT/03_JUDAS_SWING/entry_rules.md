# Judas Swing: entry rules

## 10. Entry (long; the short case is the mirror image)

| # | Condition | Source | Measurable (D) |
|---|---|---|---|
| 1 | Bullish bias set before the session | R2 (B→A) | `bias(d)=+1` from completed bars |
| 2 | Inside the early part of the killzone | R2, W23 | Bar open time ∈ [a, a+Δ) NY. a = 02:00 (London) or 09:30 (NY). Δ = 60-90 min, configurable. |
| 3 | Price trades below a reference level | R2 | $L_t\le \text{Ref}-\delta$, with Ref ∈ {midnight open, Asia low, session OR low} |
| 4 | Closes back above the reference | R2 | $C_s>\text{Ref}$ for some $s\le t+m$ |
| 5 | MSS with displacement up | R2 ("traded once MSS confirms — not faded blindly") | §7, within M bars |
| 6 | Enter on the retrace into the FVG of the MSS leg | R2 (standard sequence) | Limit at the FVG edge or CE |

## 14. Invalidation

- A close below the Judas extreme before the fill.
- The killzone ends.
- FVG invalidated.

## 15. No-trade conditions

- No bias.
- Early move *in* the bias direction (there is no Judas move).
- Excursion beyond the reference smaller than δ.
- Minimum R:R not met.
