# London Kill Zone: mathematical definitions (D)

| Symbol | Meaning | Default / range |
|---|---|---|
| $W_L$ | London killzone | [02:00, 05:00) NY |
| $W_A$ | Asia window | [19:00, 22:00) NY (R2 `killzones.md:7`) or [20:00, 00:00) |
| $\mathcal P_L$ | Pool set | $\{H(W_A), L(W_A), P_{00}, \text{PDH}, \text{PDL}\}$ |
| Other | Sequence parameters | as `../01_ICT_2022_MODEL/mathematical_definitions.md` |

## M1. Asia range

For day $d$:

$$H(W_A)=\max_{u\in W_A(d)}H_u,\qquad L(W_A)=\min_{u\in W_A(d)}L_u$$

Both are known at the end of $W_A$.

## M2. Signal

The 2022-model setup (M2 there), with $u\in W_L$ and $P\in\mathcal P_L$.

## M3. Diagnostics to report (descriptive)

- The share of days on which the day's high or low is printed inside $W_L$.
- Compare that share with the null: the share expected given $W_L$'s length and E3-style intraday volatility weights.
