# AMD: entry rules

## 10. Entry (bullish)

| # | Condition | Source | Measurable (D) |
|---|---|---|---|
| 1 | The accumulation range is complete | R2 | $[L_A,H_A]$ over $W_A$; optionally width $\le w\cdot\mathrm{ATR}_{D}$ |
| 2 | Manipulation: London trades below $L_A$ and closes back inside within N bars | R2 (N=12 on 5m as its example) | $\text{Sweep}^{\downarrow}(L_A)$ with $m=N$, $t\in W_M$ |
| 3 | *(Filtered variant)* HTF bias agrees | R2 | `bias=+1` |
| 4 | MSS with displacement up | R2 ("distribution confirmation") | §7 |
| 5 | Enter on the FVG retrace | (D) | Limit at the FVG edge or CE |

## 14. Invalidation

- A close below the manipulation extreme.
- No MSS by the end of the manipulation window (configurable: or by 08:30).

## 15. No-trade conditions

- Both sides of the Asia range swept before entry (two-sided manipulation; (D) exclusion).
- The Asia range is wider than $w\cdot\mathrm{ATR}_D$ (D, optional).
- Minimum R:R not met.
