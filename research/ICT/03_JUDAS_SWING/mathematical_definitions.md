# Judas Swing: mathematical definitions (D)

| Symbol | Meaning | Range |
|---|---|---|
| Ref | Reference level | midnight open $P_{00}$; Asia H/L; session OR H/L (first 30 min) |
| $[a,a+\Delta)$ | Early window | London a = 02:00, Δ ∈ {60, 90, 180} min; NY a = 09:30, Δ = 30 min |
| $\delta$ | Penetration beyond Ref | 1 tick to 0.25 ATR |
| $m$ | Close-back bars | 0-6 |
| $M$ | Maximum bars to MSS | 5-30 |
| $RR_{min}$ | Minimum R:R | 2-3 |

## M1. Judas event (bullish day)

$$J^{\downarrow}(t)\iff t\in[a,a+\Delta)\ \wedge\ L_t\le \text{Ref}-\delta\ \wedge\ \exists s\in[t,t+m]: C_s>\text{Ref}$$

Extreme: $X=\min_{[t,s]}L$.

## M2. Trade

Long requires $\text{bias}=+1$, $J^{\downarrow}$, $\text{MSS}^{\uparrow}$ within $M$ bars, and an FVG from the MSS leg. Then:

| Element | Definition |
|---|---|
| Entry | Per `../COMMON_DEFINITIONS.md` §6 |
| Stop | $X-b\tau$ |
| Target | Opposing reference extreme, or the next live BSL pool |

## M3. Research label (descriptive, not a signal)

R2 proposes:

$$\text{judas\_day}=\big(\text{extreme against bias printed in first killzone}\big)\wedge\big(\text{close in the opposite third of the day's range}\big).$$

- This label uses the full day, so it is **not causal**.
- Use it only to measure how often the pattern occurs.
- Compare that frequency with a random-walk null with the same volatility (see `strategy.md` §4).
