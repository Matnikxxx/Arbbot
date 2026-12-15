# NY AM Kill Zone: mathematical definitions (D)

| Symbol | Meaning | Default / range |
|---|---|---|
| $W_{NY}$ | NY AM window | [08:30, 11:00) for indices; [07:00, 10:00) for FX |
| $\mathcal P_{NY}$ | Pool set | London H/L; ONS H/L over [05:00, 09:15); OR H/L over [09:30, 10:00), known from 10:00; PDH/PDL; Asia H/L |
| $n_{news}$ | News exclusion | 0, 2, 5 minutes |
| Other | Sequence parameters | as the 2022 model |

## M1. Opening-range pool

$\text{OR}_H=\max_{[09:30,10:00)}H$. It is live only from 10:00, so setups before 10:00 cannot use it (causality).

## M2. Signal

The 2022-model setup with $u\in W_{NY}$ and $P\in\mathcal P_{NY}$, excluding bars within $n_{news}$ minutes of a scheduled release.
