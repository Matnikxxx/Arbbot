# AMD: mathematical definitions (D)

| Symbol | Meaning | Default / range |
|---|---|---|
| $W_A$ | Accumulation window | [19:00, 22:00) NY, or [20:00, 00:00), or [00:00, 02:00) |
| $W_M$ | Manipulation window | [02:00, 05:00) |
| $W_D$ | Distribution window | [08:30, 16:00) |
| $N$ | Close-back bars (5m) | 3-12 |
| $w$ | Maximum Asia width / daily ATR | none, or 0.3-0.6 |

## M1. Accumulation

$$H_A=\max_{W_A}H,\qquad L_A=\min_{W_A}L$$

## M2. Manipulation (bullish)

$$\exists t\in W_M:\ L_t<L_A\ \wedge\ \exists s\le t+N: C_s>L_A$$

with no prior $H>H_A$ in $W_M$, for the one-sided variant.

## M3. Trade

$\text{MSS}^{\uparrow}$, then FVG entry. Stop $\min_{[t,s]}L-b\tau$. Target $H_A$ (partial), then PDH. Time exit at the end of $W_D$.

## M4. Testable hypothesis (for the future phase; not run)

Let $\Delta_{NY}=C_{16:00}-C_{08:30}$.

$$H_0:\ P(\Delta_{NY}>0\mid\text{bullish manipulation})=P(\Delta_{NY}>0)$$

Test with a binomial or permutation test on held-out data, per instrument.
