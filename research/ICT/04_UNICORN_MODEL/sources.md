# Unicorn: sources

| Claim | Source(s) | Label |
|---|---|---|
| Breaker + FVG overlap; the zones must intersect | R2 `models/ict/unicorn/unicorn.md` (cites innercircletrader.net, arongroups.co, luxalgo.com, fluxcharts.com); W12 | C→A, B→A |
| Some scripts also require an overlapping inversion FVG | W13 summary | C |
| "First introduced in 2022" | A TradingView author post (search summary) | B, unverified |

## 19. GitHub implementations

- R2: specification only.
- R5 has breaker and FVG detectors (`ict/breaker_blocks.py`, `ict/fvg.py`) inside its confluence score, but no Unicorn mode.
- R6 has `ict/breakers.py` and `ict/fvg.py`, but no Unicorn mode.

## 20. TradingView implementations (titles only)

- "ICT Unicorn Model [LuxAlgo]"
- "ICT Unicorn Model [Kodexius]" (open source)
- "ICT Unicorn | Flux Charts"

(W13)

## Disagreements

- Whether an inversion FVG is also required.
- Stop at the sweep low or below the zone.

## Open items

- ICT original video: title, date, and the definition of the breaker zone.
