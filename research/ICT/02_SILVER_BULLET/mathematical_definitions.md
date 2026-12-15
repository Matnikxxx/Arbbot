# Silver Bullet: mathematical definitions (D)

The building blocks are in `../COMMON_DEFINITIONS.md`. The parameters are configurable and **not ICT rules**.

| Symbol | Meaning | Suggested range | Used by |
|---|---|---|---|
| $W_j$ | Window $j$ | [03,04), [10,11), [14,15) NY | W2, R2, R5 |
| $\text{req}_{sweep}$ | Require a sweep | {true, false} | R1/R3/R5 true; R2 false |
| $\text{ref}$ | Reference range swept | 09:00 hourly H/L; pre-window swing; session H/L | R1; R3 |
| $g$ | FVG minimum | 0 to 0.3 ATR | R1 0.3 ATR; R3 5 pips |
| $e$ | Entry point | near edge, CE, far edge | R2, R3 |
| $RR_{min}$ | Minimum R:R | 2-3 | R1 2.5; R5 2 |
| $n_{max}$ | Trades per window | 1 | R2, R3 |

## M1. Window membership

$u\in W_j \iff \text{open\_time}_{NY}(u)\in W_j$.

## M2. Draw (target) at window start $t_W$

$$D^{\uparrow}=\min\{P\in\mathcal P_{BSL}:\ P \text{ live at } t_W,\ P>C_{t_W-1}\}$$

$D^{\downarrow}$ is the mirror image. The direction is the side with the nearer draw, or the side set by bias (configurable). R1's direction rule is the side opposite to the sweep of the 09:00 range.

## M3. Setup (long)

The first $\text{FVG}^{\uparrow}$ completed at $f\in W_j$ with zone $[z_0,z_1]$, after a $\text{Sweep}^{\downarrow}$ (with extreme $X$) inside $W_j$ if $\text{req}_{sweep}$ is true.

## M4. Order

| Element | Definition |
|---|---|
| Limit | $p_e\in\{z_1,(z_0+z_1)/2,z_0\}$ |
| Stop | $p_s=X-b\tau$ if a sweep exists, else $z_0-b\tau$ (R2-style) |
| Target | $p_t=D^{\uparrow}$ |
| Condition | Place only if $(p_t-p_e)/(p_e-p_s)\ge RR_{min}$ |
| Expiry | End of $W_j$ |

## M5. Fill and exit

`../COMMON_DEFINITIONS.md` §14. Exit at the stop, the target, or a time exit (configurable: window end + h, or session end).
