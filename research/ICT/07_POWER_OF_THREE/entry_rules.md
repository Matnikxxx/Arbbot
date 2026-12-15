# PO3: entry rules

## 10. Entry (bullish day)

| # | Condition | Source | Measurable (D) |
|---|---|---|---|
| 1 | Bullish bias | R2, W24 | `bias=+1` |
| 2 | Price trades below the reference open (manipulation) during the manipulation window | R2, W24 | $L_t\le P_{open}-\delta$, $t$ in the window |
| 3 | Price reclaims the open, or closes back inside the accumulation range within N bars | R2 ("closes back inside within N bars, e.g. N=12 on 5m"; N=12 is R2's example, not ICT's) | $C_s>P_{open}$ (or > the range low), $s\le t+N$ |
| 4 | MSS with displacement up ("distribution confirmation") | R2 | §7 |
| 5 | Enter on the retrace, below or near the open | (D) | Limit at the FVG, or at $P_{open}$ |

## 14. Invalidation

- A close below the manipulation extreme.
- The manipulation window ends without a reclaim.

## 15. No-trade conditions

- No bias.
- No excursion against the bias.
- The reclaim happens too late (after the window).
