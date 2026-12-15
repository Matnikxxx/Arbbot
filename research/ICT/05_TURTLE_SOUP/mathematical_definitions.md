# Turtle Soup: mathematical definitions (D)

## Classic (daily bars)

Let $\text{LL}_{20}(t)=\min_{1\le j\le 20}L_{t-j}$. The *previous* 20-day low is the minimum over the 20 days before today, and $a(t)$ is the number of sessions since it was set.

| Element | Definition |
|---|---|
| Setup on day $t$ | $L_t<\text{LL}_{20}(t)$ and $a(t)\ge A$, with $A=4$ per the summaries |
| Order | Buy stop at $\text{LL}_{20}(t)$, active on day $t+1$ (or intraday on $t$, depending on the reading; configurable) |
| Stop | $L_t-b\tau$ |

**Plus One** (W7). The same setup one session later, with $A=3$. W6's summary also places the classic order for the next session after a close at or below the prior low. The exact difference between classic and Plus One timing is an open item.

## ICT adaptation

| Symbol | Meaning | Range |
|---|---|---|
| $\mathcal P$ | Pool set | PDH/PDL, PWH/PWL, EQH/EQL, session H/L, 20-day H/L |
| $m$ | Rejection window | 0-12 LTF bars |
| $M$ | Maximum bars to MSS | 5-30 |
| $RR_{min}$ | Minimum R:R | 2-3 |

Long:

1. $\text{Sweep}^{\downarrow}(P)$ with extreme $X$, closing back inside by bar $s$.
2. $\text{MSS}^{\uparrow}(u)$ with $u\in(s,s+M]$.
3. An FVG from that leg.
4. Order: limit in the FVG; stop $X-b\tau$; target = the opposing pool.
