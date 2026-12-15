# ICT 2022 Model: mathematical definitions (D)

The building blocks are defined in `../COMMON_DEFINITIONS.md`. Everything here is a **proposed interpretation**. Parameter values are configurable, are not ICT rules, and are listed with suggested ranges for later sensitivity testing.

## Parameters

| Symbol | Meaning | Suggested range | Used by |
|---|---|---|---|
| $W$ | Killzones | {London, NY AM, NY PM} as NY intervals | R2, R5 |
| $\mathcal P$ | Pool set | {PDH/PDL, Asia H/L, ONS H/L, OR H/L, EQH/EQL} | R2 |
| $\delta$ | Sweep penetration | 1 tick to 0.25 ATR | R4 0.25 ATR |
| $m$ | Bars to close back inside | 0-5 | R3 0 |
| $k$ | Swing lookback | 1, 2, 3, 5 | R2 2-5 |
| $M$ | Maximum bars from sweep to MSS | 5-30 entry-TF bars | R2 `max_bars_sweep_to_mss` |
| $k_d,\rho,n$ | Displacement thresholds | $k_d$ 1.0-2.0; $\rho$ 0.5-0.8; $n$ 14-20 | R1 1.5 / 0.70 / 20 |
| $g$ | FVG minimum gap | 0 to 0.3 ATR | R2 0; R1 0.3 ATR |
| $e$ | Entry point in the FVG | near edge, CE, far edge | R2 edge; R3 CE |
| $E$ | Order expiry in bars | to window end or end of day | R2 EOD |
| $b$ | Stop buffer | 1-2 ticks | R1 1 tick |
| $S_{max}$ | Maximum stop distance | instrument-specific | R2 20 points (NQ) |
| $RR_{min}$ | Minimum planned R:R | 2-3 | R2, R5: 3 |
| TF | Entry timeframe | 1, 2, 5m | R2 2m |

## M1. Bias (experimental)

$\text{bias}(d)\in\{+1,-1,0\}$, computed only from bars that closed before the session of day $d$.

Baseline option (D): $\text{sign}(C^{D}_{d-1}-\text{SMA}_{L}(C^{D})_{d-1})$, the prior daily close against a moving average.

ICT-style option: daily order flow (the direction of the last daily BOS) plus a draw on liquidity (the nearer unswept PDH/PDL or weekly level), as in R2. Every bias variant is a separate trial.

## M2. Setup event (long; the short case is the mirror image)

The setup is long at entry-TF bar $u$ if:

1. $\text{bias}=+1$, and $u$ lies in $W$.
2. There is a pool $P\in\mathcal P$ that is live at $s_0$, with $\text{Sweep}^{\downarrow}$ beginning at $s_0$ and the close back inside at $s\le s_0+m$. Sweep extreme $X=\min_{[s_0,s]}L$.
3. There is $u_1\in(s,s+M]$ with $\text{MSS}^{\uparrow}(u_1)$, and a $\text{Disp}^{\uparrow}$ candle or leg in $(s,u_1]$.
4. There is $\text{FVG}^{\uparrow}$ completed at $f\in(s,u_1+j]$ with zone $[z_0,z_1]$.

## M3. Order

| Element | Definition |
|---|---|
| Limit price | $p_e=z_1$ (near edge), $\tfrac{z_0+z_1}2$ (CE), or $z_0$ (far edge) |
| Stop | $p_s=X-b\tau$ |
| Target | $p_t$ = the lowest live BSL pool above $p_e$ at time $f$ |
| Placement condition | $(p_t-p_e)/(p_e-p_s)\ge RR_{min}$ and $p_e-p_s\le S_{max}$ |

Active from bar $f+1$ until expiry $E$.

## M4. Fill and exit

See `../COMMON_DEFINITIONS.md` §14:

- trade-through fill;
- stop-first within a bar;
- check the fill bar against the stop;
- costs on every fill.

## M5. Invalidation before fill

Cancel if any of these occur first:

- $C<X$ (a close beyond the sweep extreme);
- $C<z_0$ (FVG invalidated);
- the target is traded;
- the window ends.
