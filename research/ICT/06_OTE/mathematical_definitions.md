# OTE: mathematical definitions (D)

| Symbol | Meaning | Range |
|---|---|---|
| anchor | Leg anchors | wick-to-wick (H/L) or body-to-body (O/C). R2 calls body-to-body the "ICT convention" (C→A, unverified). |
| $f_1,f_2$ | Zone edges | (0.62, 0.79), or (0.618, 0.786) |
| $f^*$ | Sweet spot | 0.705 |
| $f_{fail}$ | Failed-OTE level | 0.89 (R2) |
| $k$ | Swing lookback for the anchors | 1-5 |

**A note on 0.705.** R2 describes 0.705 as the "midpoint of 61.8 and 79". The arithmetic midpoint of 0.618 and 0.79 is 0.704; of 0.62 and 0.79 it is 0.705. The difference is immaterial, but sources word it differently (W21).

## M1. Leg (bullish)

$A$ = a confirmed swing low at $t_A$. $Z$ = the highest high after $t_A$ that is a confirmed swing high at $t_Z$. The leg must contain a displacement candle (§5); this is optional and configurable. The leg is known at $t_Z+k$.

## M2. Levels

$$P(f)=Z-f(Z-A)$$

| Level | Value |
|---|---|
| Zone | $[P(f_2),P(f_1)]$ |
| Entry | $P(f^*)$ |
| Fail | $P(f_{fail})$ |
| Targets | $Z+0.27(Z-A)$, $Z+0.62(Z-A)$ |

## M3. Order

| Element | Definition |
|---|---|
| Limit | $P(f^*)$, active from $t_Z+k+1$ |
| Stop | $A-b\tau$ |
| Cancel | if $L\le A$ before the fill, or $C\le P(f_{fail})$, or $H>Z$ (configurable) |
