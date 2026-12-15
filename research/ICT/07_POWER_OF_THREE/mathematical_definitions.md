# PO3: mathematical definitions (D)

| Symbol | Meaning | Range |
|---|---|---|
| $P_{open}$ | Reference open | midnight NY open (default); 18:00 Globex open; 09:30 open |
| $W_M$ | Manipulation window | 02:00-05:00 NY (R2) |
| $\delta$ | Excursion | 1 tick to 0.25 ATR |
| $N$ | Reclaim bars | 3-12 (R2 example: 12 on 5m) |
| $q$ | Anatomy fraction | 1/3 (R2 default) or 0.20 (R2's "stricter" variant from notes) |

## M1. Signal (bullish)

1. $\text{bias}=+1$.
2. There is $t\in W_M$ with $L_t\le P_{open}-\delta$.
3. There is $s\le t+N$ with $C_s>P_{open}$.
4. $\text{MSS}^{\uparrow}$ follows.

Then: entry per the FVG; stop below $\min_{[t,s]}L$.

## M2. Descriptive day label (not causal; research only)

Let the day's range be $[L_D,H_D]$ and the position of a price $x$ be $\pi(x)=(x-L_D)/(H_D-L_D)$.

$$\text{PO3}^{\uparrow}_{day}\iff \pi(O_D)\le q\ \wedge\ \pi(C_D)\ge 1-q\ \wedge\ \text{(the low printed before the high)}$$

R2's alternative label: the first side broken differs from the side of the close, *and* the close is in the outer third.

Use the label only to measure frequencies against a random-walk null with matched volatility. Never use it as an input to a trade decision.
