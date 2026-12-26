# Prop search round 3

Pre-registered 2026-12-26 before any result. 16 daily swing candidates built from the notes (higher-timeframe bias, discount, liquidity sweep, change in state of delivery, opposing liquidity as target) plus an RSI2 baseline. Cumulative trials 279. Chosen on 2011-2018 over five index markets; 2019 to 2026-11 read once, only for the chosen one. The round 2 momentum rule is re-tested unchanged on data it was not chosen on (US indices 2010-2017, and DAX, FTSE, Nikkei in all years). [Experimental]

| Market | Sessions | First | Last |
|---|---|---|---|
| NSXUSD | 3870 | 2010-11-15 | 2026-11-13 |
| SPXUSD | 3690 | 2010-11-15 | 2026-11-13 |
| GRXEUR | 3865 | 2010-11-15 | 2026-11-13 |
| UKXGBP | 3916 | 2010-11-15 | 2026-11-13 |
| JPXJPY | 2815 | 2011-03-14 | 2026-11-13 |

## Development only

| Candidate | Trades | Win% | Gross R | Net R | Total R | t (daily) | Markets positive |
|---|---|---|---|---|---|---|---|
| discount_long_1.5atr | 734 | 59.9 | 0.054 | -0.01 | -7.2 | -0.25 | 3/5 |
| discount_long_3.0atr | 645 | 64.8 | 0.031 | -0.005 | -3.4 | -0.22 | 3/5 |
| discount_both_1.5atr | 1009 | 57.2 | 0.019 | -0.034 | -34.6 | -1.09 | 2/5 |
| discount_both_3.0atr | 887 | 61.3 | 0.004 | -0.026 | -23.1 | -1.3 | 2/5 |
| sweep_long_1.5atr | 933 | 64.0 | 0.011 | -0.046 | -43.2 | -1.63 | 0/5 |
| sweep_long_3.0atr | 831 | 66.9 | 0.013 | -0.019 | -16.1 | -1.07 | 0/5 |
| sweep_both_1.5atr | 1190 | 62.4 | -0.007 | -0.057 | -67.6 | -2.32 | 0/5 |
| sweep_both_3.0atr | 1065 | 64.7 | -0.004 | -0.032 | -34.6 | -2.04 | 0/5 |
| cisd_long_1.5atr | 174 | 69.0 | 0.031 | -0.023 | -4.0 | -0.42 | 1/5 |
| cisd_long_3.0atr | 172 | 71.5 | 0.015 | -0.015 | -2.6 | -0.44 | 3/5 |
| cisd_both_1.5atr | 241 | 65.1 | -0.001 | -0.045 | -10.9 | -0.95 | 1/5 |
| cisd_both_3.0atr | 238 | 68.1 | 0.008 | -0.017 | -4.0 | -0.56 | 1/5 |
| rsi2_long_1.5atr | 342 | 66.7 | 0.197 | 0.141 | 48.1 | 2.42 | 5/5 |
| rsi2_long_3.0atr | 291 | 71.5 | 0.119 | 0.088 | 25.5 | 2.42 | 5/5 |
| rsi2_both_1.5atr | 425 | 64.2 | 0.154 | 0.104 | 44.2 | 2.1 | 5/5 |
| rsi2_both_3.0atr | 365 | 68.5 | 0.101 | 0.074 | 27.1 | 2.47 | 5/5 |

Chosen: rsi2_both_3.0atr

## Frozen intraday momentum on data it was not chosen on

| Market | Period | Stats |
|---|---|---|
| NSXUSD | early | {'n': 1457, 'win': 35.3, 'gross': 0.046, 'net': -0.042, 'total': -61.4, 't': -2.54} |
| NSXUSD | development | {'n': 1666, 'win': 36.3, 'gross': 0.057, 'net': -0.024, 'total': -40.5, 't': -1.57} |
| NSXUSD | holdout | {'n': 1410, 'win': 42.7, 'gross': 0.064, 'net': 0.048, 'total': 67.2, 't': 3.06} |
| SPXUSD | early | {'n': 893, 'win': 34.7, 'gross': 0.03, 'net': -0.025, 'total': -22.4, 't': -1.26} |
| SPXUSD | development | {'n': 1101, 'win': 35.6, 'gross': 0.037, 'net': -0.015, 'total': -17.0, 't': -0.86} |
| SPXUSD | holdout | {'n': 1440, 'win': 41.4, 'gross': 0.052, 'net': 0.028, 'total': 40.4, 't': 1.72} |
| GRXEUR | early | {'n': 1859, 'win': 33.5, 'gross': 0.02, 'net': -0.007, 'total': -13.7, 't': -0.56} |
| GRXEUR | development | {'n': 2103, 'win': 34.1, 'gross': 0.025, 'net': -0.001, 'total': -2.8, 't': -0.11} |
| GRXEUR | holdout | {'n': 1575, 'win': 34.5, 'gross': 0.02, 'net': -0.007, 'total': -10.7, 't': -0.48} |
| UKXGBP | early | {'n': 1847, 'win': 30.8, 'gross': 0.005, 'net': -0.045, 'total': -82.7, 't': -3.4} |
| UKXGBP | development | {'n': 2111, 'win': 31.1, 'gross': 0.011, 'net': -0.038, 'total': -80.1, 't': -3.06} |
| UKXGBP | holdout | {'n': 1909, 'win': 31.9, 'gross': -0.007, 'net': -0.051, 'total': -96.9, 't': -3.81} |
| JPXJPY | early | {'n': 206, 'win': 34.0, 'gross': -0.026, 'net': -0.091, 'total': -18.8, 't': -2.08} |
| JPXJPY | development | {'n': 319, 'win': 32.9, 'gross': -0.015, 'net': -0.082, 'total': -26.3, 't': -2.37} |
| JPXJPY | holdout | {'n': 1160, 'win': 38.6, 'gross': 0.042, 'net': -0.014, 'total': -16.3, 't': -0.81} |

All unseen data: {'n': 11550, 'win': 33.8, 'gross': 0.02, 'net': -0.028, 'total': -319.7, 't': -4.45}. Confirmed: False

## rsi2_both_3.0atr: holdout (read once)

| Period | Stats |
|---|---|
| development | {'n': 365, 'win': 68.5, 'gross': 0.101, 'net': 0.074, 'total': 27.1, 't': 2.47} |
| holdout | {'n': 447, 'win': 67.6, 'gross': 0.064, 'net': 0.043, 'total': 19.4, 't': 1.57} |
| recent | {'n': 110, 'win': 70.0, 'gross': 0.099, 'net': 0.077, 'total': 8.5, 't': 1.57} |
| holdout NSXUSD | {'n': 95, 'win': 73.7, 'gross': 0.147, 'net': 0.13, 'total': 12.4, 't': 2.87} |
| holdout SPXUSD | {'n': 90, 'win': 72.2, 'gross': 0.133, 'net': 0.11, 'total': 9.9, 't': 2.12} |
| holdout GRXEUR | {'n': 87, 'win': 58.6, 'gross': 0.002, 'net': -0.017, 'total': -1.5, 't': -0.33} |
| holdout UKXGBP | {'n': 84, 'win': 63.1, 'gross': -0.057, 'net': -0.084, 'total': -7.1, 't': -1.47} |
| holdout JPXJPY | {'n': 91, 'win': 69.2, 'gross': 0.08, 'net': 0.062, 'total': 5.6, 't': 1.25} |

Confirmed: False
