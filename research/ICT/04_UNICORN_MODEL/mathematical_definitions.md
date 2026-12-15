# Unicorn: mathematical definitions (D)

| Symbol | Meaning | Range |
|---|---|---|
| $k$ | Swing lookback | 1-5 |
| $\delta,m$ | Sweep parameters | as `../COMMON_DEFINITIONS.md` §3 |
| zone_B | Breaker zone | range or body of the last up-candle at SH₁ (bullish) |
| zone_F | FVG zone | §6 |
| $e$ | Entry point in the intersection | edge or CE |

## M1. Sequence (bullish)

There are confirmed swings $\text{SL}_1$ at $t_1$ and $\text{SH}_1$ at $t_2$, with $t_1<t_2$. Then:

1. A $\text{Sweep}^{\downarrow}$ of level $L_{t_1}$ occurs at $t_3>t_2$, with extreme $X$.
2. $\text{MSS}^{\uparrow}$ occurs at $t_4>t_3$, defined by $C_{t_4}>H_{t_2}$.

## M2. Zones

| Zone | Definition |
|---|---|
| Breaker | $b=\max\{j\le t_2: C_j>O_j\}$ near $\text{SH}_1$. $Z_B=[L_b,H_b]$ (range) or $[O_b,C_b]$ (body). |
| FVG | $Z_F$ = any $\text{FVG}^{\uparrow}$ completed in $(t_3,t_4+j]$ |

$$Z_U=Z_B\cap Z_F=[\max(\text{lo}_B,\text{lo}_F),\ \min(\text{hi}_B,\text{hi}_F)]$$

$Z_U$ is valid if $\text{lo}<\text{hi}$, and optionally if $\text{hi}-\text{lo}\ge w_{min}$.

## M3. Order

| Element | Definition |
|---|---|
| Limit | $\text{hi}(Z_U)$ or the midpoint |
| Stop | $X-b\tau$ or $\text{lo}(Z_U)-b\tau$ |
| Target | Next live BSL pool |
| Validity | First touch only. Cancel on $C<\text{lo}(Z_U)$. |
