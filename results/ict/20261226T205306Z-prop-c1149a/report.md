# Prop-model search

Prop search round 2, pre-registered 2026-12-26 before its results: 12 intraday momentum candidates (not ICT), chosen because round 1 lost to costs and only its opening-range baseline was positive. Cumulative trials 263. Win-rate floor removed. Chosen on 2018-2022 only; the holdout has not been read in round 1. A pass needs holdout net R > 0 with t >= 1.65. [Experimental]

## Development only (2018-01-01 to 2022-12-31)

| Candidate | Trades | Win% | Gross R | Net R | Total R | t (daily) | Worst market net R |
|---|---|---|---|---|---|---|---|
| noise_b1.0 | 1888 | 38.2 | 0.078 | 0.051 | 97.2 | 2.26 | 0.045 |
| noise_b1.5 | 1221 | 39.7 | 0.07 | 0.043 | 52.2 | 1.53 | 0.041 |
| noise_b1.0_tp1 | 1888 | 41.5 | 0.074 | 0.047 | 89.2 | 2.83 | 0.044 |
| orbeod30 | 2175 | 46.3 | 0.035 | 0.001 | 2.6 | 0.04 | -0.004 |
| orbeod60 | 1851 | 49.3 | 0.051 | 0.018 | 33.6 | 0.62 | 0.009 |
| last30 | 2289 | 43.4 | -0.048 | -0.108 | -247.7 | -5.48 | -0.134 |
| noise_trend_b1.0 | 1165 | 37.8 | 0.06 | 0.033 | 38.5 | 1.22 | 0.014 |
| noise_trend_b1.5 | 742 | 40.3 | 0.051 | 0.023 | 17.0 | 0.67 | 0.019 |
| noise_trend_b1.0_tp1 | 1165 | 41.5 | 0.07 | 0.043 | 50.1 | 2.04 | 0.03 |
| orbeod30_trend | 1117 | 47.3 | -0.005 | -0.039 | -43.4 | -1.05 | -0.042 |
| orbeod60_trend | 950 | 48.9 | -0.003 | -0.036 | -33.8 | -0.97 | -0.036 |
| last30_trend | 1610 | 43.3 | -0.047 | -0.109 | -174.8 | -4.56 | -0.133 |

Chosen: noise_b1.0_tp1

| Period | Stats |
|---|---|
| development | {'n': 1888, 'win': 41.5, 'gross': 0.074, 'net': 0.047, 'total': 89.2, 't': 2.83} |
| holdout | {'n': 1352, 'win': 42.5, 'gross': 0.048, 'net': 0.031, 'total': 41.9, 't': 1.56} |
| y2026 | {'n': 365, 'win': 37.0, 'gross': 0.012, 'net': -0.002, 'total': -0.6, 't': -0.04} |

## Prop-firm challenge replay (assumed generic rules, closed-trade equity)

Trades 3240, trading days 1361, worst day -4.86R, best day 3.95R, max drawdown 25.77R, longest run without a win 18 trades.

| Rules | Risk % | Attempts | Pass % | Fail daily % | Fail max % | Timeout % | Median days to pass | Unfinished |
|---|---|---|---|---|---|---|---|---|
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 0.5 | 311 | 92.9 | 0.0 | 7.1 | 0.0 | 184.0 | 97 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 1.0 | 356 | 72.2 | 0.0 | 27.8 | 0.0 | 90.0 | 52 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 2.0 | 407 | 33.9 | 37.3 | 28.7 | 0.0 | 27.0 | 1 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 0.5 | 318 | 91.8 | 0.0 | 8.2 | 0.0 | 161.5 | 90 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 1.0 | 356 | 75.0 | 0.0 | 25.0 | 0.0 | 76.0 | 52 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 2.0 | 407 | 29.7 | 40.8 | 29.5 | 0.0 | 37.0 | 1 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 0.5 | 375 | 64.5 | 0.0 | 35.5 | 0.0 | 116.5 | 33 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 1.0 | 407 | 45.7 | 17.2 | 37.1 | 0.0 | 38.0 | 1 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 2.0 | 407 | 15.5 | 71.7 | 12.8 | 0.0 | 16.0 | 1 |
