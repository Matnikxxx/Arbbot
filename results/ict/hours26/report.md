# HOURS

Round 26, frozen 2026-12-27 before any time-of-day result from 2023 on was read. 163,800 windows (15 markets, 14 day signs, all half-hour pairs from 20:00 to 16:00 New York) were scanned on 2011-2022, so a dev t near 3 is expected from luck. Weekday signs were left out. For each market the window with the best average t over itself and its eight neighbours was kept if that average is 2 or more and both halves have t above 1: six markets. Sizes: 1% monthly volatility each on 2012-2022. Pass: t >= 1.65 from 2023 to 2026-11-13. The primary test is the account of all six; the second account adds cards 27 and 25, whose years from 2019 have been seen. Costs are assumed: 0.01% a round trip, 0.015% on crosses. [Experimental]


## Costs x1

| Rule | Period | Trades | Win % | Average % | t |
|---|---|---|---|---|---|
| us100_night | dev | 2806 | 55.1 | 0.029 | 3.39 |
| us100_night | test | 944 | 53.1 | 0.012 | 0.83 |
| us100_night | y2025 | 256 | 52.7 | -0.008 | -0.26 |
| us100_night | y2026 | 225 | 54.2 | 0.047 | 1.31 |
| gold_london | dev | 1348 | 54.4 | 0.044 | 3.27 |
| gold_london | test | 399 | 44.4 | -0.078 | -2.45 |
| gold_london | y2025 | 77 | 36.4 | -0.163 | -2.17 |
| gold_london | y2026 | 118 | 45.8 | -0.062 | -0.72 |
| eurusd_london | dev | 1294 | 52.1 | 0.014 | 2.29 |
| eurusd_london | test | 497 | 50.9 | -0.000 | -0.03 |
| eurusd_london | y2025 | 176 | 55.1 | -0.006 | -0.40 |
| eurusd_london | y2026 | 96 | 47.9 | -0.001 | -0.06 |
| eurgbp_london | dev | 1327 | 53.4 | 0.020 | 2.19 |
| eurgbp_london | test | 419 | 55.1 | 0.012 | 1.42 |
| eurgbp_london | y2025 | 185 | 57.3 | 0.018 | 1.41 |
| eurgbp_london | y2026 | 62 | 58.1 | 0.030 | 1.96 |
| usdcad_morning | dev | 1268 | 51.4 | 0.012 | 2.13 |
| usdcad_morning | test | 408 | 50.2 | -0.008 | -0.99 |
| usdcad_morning | y2025 | 130 | 40.0 | -0.032 | -2.62 |
| usdcad_morning | y2026 | 115 | 55.7 | 0.002 | 0.17 |
| nzdcad_night | dev | 1440 | 52.4 | 0.017 | 1.64 |
| nzdcad_night | test | 419 | 43.2 | -0.056 | -3.26 |
| nzdcad_night | y2025 | 106 | 44.3 | -0.066 | -1.92 |
| nzdcad_night | y2026 | 115 | 44.3 | -0.029 | -0.94 |
| bounce | dev | 729 | 63.1 | 0.144 | 2.53 |
| bounce | test | 269 | 59.5 | 0.224 | 2.48 |
| bounce | y2025 | 75 | 62.7 | 0.351 | 1.81 |
| bounce | y2026 | 62 | 50.0 | -0.014 | -0.07 |
| down3 | dev | 129 | 68.2 | 0.492 | 2.54 |
| down3 | test | 43 | 67.4 | 0.581 | 2.21 |
| down3 | y2025 | 9 | 66.7 | 0.260 | 0.29 |
| down3 | y2026 | 13 | 46.2 | 0.211 | 0.54 |

### Account six: {'us100_night': 0.59, 'gold_london': 0.57, 'eurusd_london': 1.31, 'eurgbp_london': 1.15, 'usdcad_morning': 1.66, 'nzdcad_night': 0.7}

- dev: {'total_pct': 462.9, 'per_year_pct': 17.0, 'worst_drop_pct': -12.3, 'sharpe': 1.63, 't': 5.4, 'losing_months': {2012: 4, 2013: 3, 2014: 4, 2015: 1, 2016: 3, 2017: 3, 2018: 2, 2019: 4, 2020: 5, 2021: 4, 2022: 4}}, trades 9483, win 53.4%, weeks with a trade 574
- test: {'total_pct': -24.6, 'per_year_pct': -6.9, 'worst_drop_pct': -31.5, 'sharpe': -0.86, 't': -1.69, 'losing_months': {2023: 10, 2024: 6, 2025: 7, 2026: 7}}, trades 3086, win 50.2%, weeks with a trade 202
- y2025: {'total_pct': -16.6, 'per_year_pct': -16.6, 'worst_drop_pct': -17.5, 'sharpe': -2.14, 't': -2.14, 'losing_months': {2025: 7}}, trades 930, win 50.0%, weeks with a trade 53
- y2026: {'total_pct': 1.9, 'per_year_pct': 2.1, 'worst_drop_pct': -8.5, 'sharpe': 0.29, 't': 0.28, 'losing_months': {2026: 7}}, trades 731, win 51.0%, weeks with a trade 46

| Period | Account % | Trades | Win % |
|---|---|---|---|
| 2012 | 15.07 | 923 | 54 |
| 2013 | 22.40 | 966 | 54 |
| 2014 | 9.26 | 729 | 53 |
| 2015 | 43.83 | 811 | 57 |
| 2016 | 16.19 | 956 | 53 |
| 2017 | 10.05 | 904 | 54 |
| 2018 | 24.98 | 869 | 55 |
| 2019 | 11.17 | 754 | 52 |
| 2020 | 6.48 | 1006 | 50 |
| 2021 | 12.49 | 788 | 55 |
| 2022 | 19.52 | 777 | 52 |
| 2023 | -8.26 | 700 | 50 |
| 2024 | -3.26 | 725 | 50 |
| 2025 | -16.61 | 930 | 50 |
| 2026 | 1.90 | 731 | 51 |

| Period | Account % | Trades | Win % |
|---|---|---|---|
| 2023-01 | -2.50 | 105 | 49 |
| 2023-02 | 5.78 | 71 | 68 |
| 2023-03 | -0.50 | 30 | 43 |
| 2023-04 | -0.68 | 31 | 42 |
| 2023-05 | -1.42 | 39 | 46 |
| 2023-06 | -0.71 | 30 | 47 |
| 2023-07 | -0.55 | 39 | 54 |
| 2023-08 | -1.33 | 63 | 44 |
| 2023-09 | -0.33 | 47 | 55 |
| 2023-10 | -2.85 | 62 | 45 |
| 2023-11 | 2.67 | 92 | 58 |
| 2023-12 | -5.75 | 91 | 41 |
| 2024-01 | -0.16 | 81 | 54 |
| 2024-02 | 2.06 | 41 | 54 |
| 2024-03 | 1.32 | 49 | 51 |
| 2024-04 | 0.79 | 47 | 49 |
| 2024-05 | 0.07 | 84 | 50 |
| 2024-06 | -2.95 | 64 | 44 |
| 2024-07 | -1.57 | 67 | 49 |
| 2024-08 | -2.64 | 86 | 47 |
| 2024-09 | 0.39 | 90 | 52 |
| 2024-10 | -0.93 | 43 | 44 |
| 2024-11 | -0.02 | 39 | 44 |
| 2024-12 | 0.45 | 34 | 59 |
| 2025-01 | -0.33 | 45 | 53 |
| 2025-02 | 0.38 | 61 | 49 |
| 2025-03 | -4.59 | 92 | 42 |
| 2025-04 | -4.41 | 103 | 47 |
| 2025-05 | -2.65 | 102 | 51 |
| 2025-06 | -2.62 | 103 | 48 |
| 2025-07 | 0.52 | 103 | 51 |
| 2025-08 | 0.55 | 65 | 54 |
| 2025-09 | 1.16 | 67 | 70 |
| 2025-10 | 1.78 | 60 | 57 |
| 2025-11 | -3.82 | 49 | 43 |
| 2025-12 | -3.66 | 80 | 41 |
| 2026-01 | -0.74 | 76 | 50 |
| 2026-02 | -0.54 | 99 | 55 |
| 2026-03 | 4.96 | 58 | 60 |
| 2026-04 | 0.89 | 73 | 56 |
| 2026-05 | 1.56 | 75 | 55 |
| 2026-06 | -0.38 | 58 | 53 |
| 2026-07 | -1.48 | 51 | 45 |
| 2026-08 | -2.59 | 91 | 45 |
| 2026-09 | -2.02 | 85 | 41 |
| 2026-10 | -1.34 | 44 | 45 |
| 2026-11 | 3.86 | 21 | 67 |

| Period | Account % | Trades | Win % |
|---|---|---|---|
| 2026-10-26/2026-11-01 | 0.94 | 14 | 64 |
| 2026-11-02/2026-11-08 | 2.28 | 14 | 64 |
| 2026-11-09/2026-11-15 | 1.54 | 7 | 71 |

### Account six_plus_dips: {'us100_night': 0.59, 'gold_london': 0.57, 'eurusd_london': 1.31, 'eurgbp_london': 1.15, 'usdcad_morning': 1.66, 'nzdcad_night': 0.7, 'bounce': 0.25, 'down3': 0.45}

- dev: {'total_pct': 858.7, 'per_year_pct': 22.8, 'worst_drop_pct': -13.8, 'sharpe': 1.93, 't': 6.39, 'losing_months': {2012: 2, 2013: 2, 2014: 3, 2015: 2, 2016: 3, 2017: 3, 2018: 3, 2019: 2, 2020: 4, 2021: 3, 2022: 3}}, trades 10341, win 54.3%, weeks with a trade 574
- test: {'total_pct': -2.3, 'per_year_pct': -0.6, 'worst_drop_pct': -16.8, 'sharpe': -0.02, 't': -0.05, 'losing_months': {2023: 6, 2024: 4, 2025: 6, 2026: 6}}, trades 3398, win 51.1%, weeks with a trade 202
- y2025: {'total_pct': -9.3, 'per_year_pct': -9.3, 'worst_drop_pct': -14.6, 'sharpe': -0.92, 't': -0.92, 'losing_months': {2025: 6}}, trades 1014, win 51.1%, weeks with a trade 53
- y2026: {'total_pct': 2.8, 'per_year_pct': 3.0, 'worst_drop_pct': -9.0, 'sharpe': 0.48, 't': 0.46, 'losing_months': {2026: 6}}, trades 806, win 50.9%, weeks with a trade 46

| Period | Account % | Trades | Win % |
|---|---|---|---|
| 2012 | 27.40 | 1000 | 54 |
| 2013 | 31.05 | 1045 | 56 |
| 2014 | 16.30 | 795 | 54 |
| 2015 | 48.81 | 890 | 57 |
| 2016 | 13.30 | 1030 | 54 |
| 2017 | 15.05 | 975 | 54 |
| 2018 | 24.42 | 955 | 55 |
| 2019 | 17.25 | 830 | 53 |
| 2020 | 15.82 | 1090 | 52 |
| 2021 | 19.88 | 869 | 56 |
| 2022 | 25.67 | 862 | 52 |
| 2023 | 1.22 | 767 | 51 |
| 2024 | 3.51 | 809 | 51 |
| 2025 | -9.27 | 1015 | 51 |
| 2026 | 2.77 | 807 | 51 |

| Period | Account % | Trades | Win % |
|---|---|---|---|
| 2023-01 | -0.86 | 110 | 50 |
| 2023-02 | 5.95 | 76 | 67 |
| 2023-03 | 1.37 | 36 | 50 |
| 2023-04 | -0.57 | 34 | 44 |
| 2023-05 | 0.60 | 45 | 49 |
| 2023-06 | 1.26 | 35 | 51 |
| 2023-07 | 0.57 | 43 | 58 |
| 2023-08 | -0.07 | 71 | 48 |
| 2023-09 | -0.30 | 57 | 53 |
| 2023-10 | -3.75 | 70 | 44 |
| 2023-11 | 3.23 | 95 | 59 |
| 2023-12 | -5.73 | 95 | 42 |
| 2024-01 | 0.39 | 89 | 56 |
| 2024-02 | 2.99 | 47 | 55 |
| 2024-03 | 1.66 | 58 | 53 |
| 2024-04 | 1.43 | 55 | 49 |
| 2024-05 | 1.08 | 89 | 52 |
| 2024-06 | -2.57 | 69 | 45 |
| 2024-07 | -2.84 | 76 | 50 |
| 2024-08 | -0.56 | 94 | 48 |
| 2024-09 | 0.74 | 96 | 53 |
| 2024-10 | -0.68 | 52 | 44 |
| 2024-11 | 0.28 | 44 | 43 |
| 2024-12 | 1.70 | 40 | 62 |
| 2025-01 | 2.81 | 53 | 58 |
| 2025-02 | 0.21 | 64 | 48 |
| 2025-03 | -6.23 | 100 | 42 |
| 2025-04 | -1.44 | 111 | 48 |
| 2025-05 | -1.65 | 108 | 51 |
| 2025-06 | -1.47 | 113 | 50 |
| 2025-07 | 1.45 | 110 | 55 |
| 2025-08 | 0.72 | 71 | 55 |
| 2025-09 | 1.53 | 75 | 71 |
| 2025-10 | 2.44 | 66 | 58 |
| 2025-11 | -4.34 | 57 | 44 |
| 2025-12 | -3.29 | 87 | 43 |
| 2026-01 | -0.13 | 83 | 49 |
| 2026-02 | 0.29 | 105 | 54 |
| 2026-03 | 3.33 | 66 | 55 |
| 2026-04 | 2.98 | 78 | 58 |
| 2026-05 | 2.33 | 80 | 55 |
| 2026-06 | -1.48 | 66 | 52 |
| 2026-07 | -1.01 | 60 | 45 |
| 2026-08 | -1.96 | 98 | 47 |
| 2026-09 | -1.86 | 93 | 44 |
| 2026-10 | -1.63 | 52 | 46 |
| 2026-11 | 2.08 | 26 | 58 |

| Period | Account % | Trades | Win % |
|---|---|---|---|
| 2026-10-26/2026-11-01 | 1.39 | 15 | 67 |
| 2026-11-02/2026-11-08 | 1.81 | 16 | 56 |
| 2026-11-09/2026-11-15 | 0.27 | 10 | 60 |

## Costs x1.5

| Rule | Period | Trades | Win % | Average % | t |
|---|---|---|---|---|---|
| us100_night | dev | 2806 | 54.7 | 0.024 | 2.80 |
| us100_night | test | 944 | 52.9 | 0.007 | 0.49 |
| us100_night | y2025 | 256 | 52.7 | -0.013 | -0.41 |
| us100_night | y2026 | 225 | 54.2 | 0.042 | 1.17 |
| gold_london | dev | 1348 | 53.8 | 0.039 | 2.90 |
| gold_london | test | 399 | 44.1 | -0.083 | -2.61 |
| gold_london | y2025 | 77 | 36.4 | -0.168 | -2.24 |
| gold_london | y2026 | 118 | 44.9 | -0.067 | -0.78 |
| eurusd_london | dev | 1294 | 50.3 | 0.009 | 1.47 |
| eurusd_london | test | 497 | 49.5 | -0.005 | -0.72 |
| eurusd_london | y2025 | 176 | 54.0 | -0.011 | -0.74 |
| eurusd_london | y2026 | 96 | 46.9 | -0.006 | -0.46 |
| eurgbp_london | dev | 1327 | 51.5 | 0.013 | 1.37 |
| eurgbp_london | test | 419 | 53.7 | 0.004 | 0.53 |
| eurgbp_london | y2025 | 185 | 55.7 | 0.011 | 0.82 |
| eurgbp_london | y2026 | 62 | 54.8 | 0.022 | 1.47 |
| usdcad_morning | dev | 1268 | 50.2 | 0.007 | 1.22 |
| usdcad_morning | test | 408 | 48.8 | -0.013 | -1.63 |
| usdcad_morning | y2025 | 130 | 38.5 | -0.037 | -3.03 |
| usdcad_morning | y2026 | 115 | 55.7 | -0.003 | -0.19 |
| nzdcad_night | dev | 1440 | 51.6 | 0.009 | 0.91 |
| nzdcad_night | test | 419 | 42.5 | -0.064 | -3.69 |
| nzdcad_night | y2025 | 106 | 44.3 | -0.074 | -2.14 |
| nzdcad_night | y2026 | 115 | 43.5 | -0.037 | -1.18 |
| bounce | dev | 729 | 63.1 | 0.144 | 2.53 |
| bounce | test | 269 | 59.5 | 0.224 | 2.48 |
| bounce | y2025 | 75 | 62.7 | 0.351 | 1.81 |
| bounce | y2026 | 62 | 50.0 | -0.014 | -0.07 |
| down3 | dev | 129 | 68.2 | 0.492 | 2.54 |
| down3 | test | 43 | 67.4 | 0.581 | 2.21 |
| down3 | y2025 | 9 | 66.7 | 0.260 | 0.29 |
| down3 | y2026 | 13 | 46.2 | 0.211 | 0.54 |

### Account six: {'us100_night': 0.59, 'gold_london': 0.57, 'eurusd_london': 1.31, 'eurgbp_london': 1.15, 'usdcad_morning': 1.66, 'nzdcad_night': 0.7}

- dev: {'total_pct': 241.1, 'per_year_pct': 11.8, 'worst_drop_pct': -14.7, 'sharpe': 1.16, 't': 3.84, 'losing_months': {2012: 5, 2013: 5, 2014: 4, 2015: 1, 2016: 4, 2017: 3, 2018: 4, 2019: 5, 2020: 7, 2021: 5, 2022: 4}}, trades 9483, win 52.5%, weeks with a trade 574
- test: {'total_pct': -36.0, 'per_year_pct': -10.8, 'worst_drop_pct': -40.4, 'sharpe': -1.34, 't': -2.65, 'losing_months': {2023: 10, 2024: 8, 2025: 8, 2026: 7}}, trades 3086, win 49.4%, weeks with a trade 202
- y2025: {'total_pct': -21.0, 'per_year_pct': -21.0, 'worst_drop_pct': -21.8, 'sharpe': -2.72, 't': -2.72, 'losing_months': {2025: 8}}, trades 930, win 49.2%, weeks with a trade 53
- y2026: {'total_pct': -1.8, 'per_year_pct': -2.0, 'worst_drop_pct': -10.1, 'sharpe': -0.2, 't': -0.19, 'losing_months': {2026: 7}}, trades 731, win 50.3%, weeks with a trade 46

### Account six_plus_dips: {'us100_night': 0.59, 'gold_london': 0.57, 'eurusd_london': 1.31, 'eurgbp_london': 1.15, 'usdcad_morning': 1.66, 'nzdcad_night': 0.7, 'bounce': 0.25, 'down3': 0.45}

- dev: {'total_pct': 481.0, 'per_year_pct': 17.3, 'worst_drop_pct': -14.4, 'sharpe': 1.5, 't': 4.99, 'losing_months': {2012: 3, 2013: 3, 2014: 3, 2015: 2, 2016: 4, 2017: 3, 2018: 3, 2019: 2, 2020: 5, 2021: 3, 2022: 5}}, trades 10341, win 53.4%, weeks with a trade 574
- test: {'total_pct': -17.1, 'per_year_pct': -4.7, 'worst_drop_pct': -26.0, 'sharpe': -0.51, 't': -1.01, 'losing_months': {2023: 6, 2024: 5, 2025: 7, 2026: 7}}, trades 3398, win 50.4%, weeks with a trade 202
- y2025: {'total_pct': -14.0, 'per_year_pct': -14.0, 'worst_drop_pct': -17.0, 'sharpe': -1.45, 't': -1.45, 'losing_months': {2025: 7}}, trades 1014, win 50.4%, weeks with a trade 53
- y2026: {'total_pct': -1.0, 'per_year_pct': -1.1, 'worst_drop_pct': -10.5, 'sharpe': -0.09, 't': -0.09, 'losing_months': {2026: 7}}, trades 806, win 50.2%, weeks with a trade 46

## Costs x2

| Rule | Period | Trades | Win % | Average % | t |
|---|---|---|---|---|---|
| us100_night | dev | 2806 | 53.7 | 0.019 | 2.22 |
| us100_night | test | 944 | 51.6 | 0.002 | 0.15 |
| us100_night | y2025 | 256 | 51.6 | -0.018 | -0.57 |
| us100_night | y2026 | 225 | 53.8 | 0.037 | 1.04 |
| gold_london | dev | 1348 | 53.5 | 0.034 | 2.53 |
| gold_london | test | 399 | 44.1 | -0.088 | -2.77 |
| gold_london | y2025 | 77 | 36.4 | -0.173 | -2.31 |
| gold_london | y2026 | 118 | 44.9 | -0.072 | -0.84 |
| eurusd_london | dev | 1294 | 48.9 | 0.004 | 0.64 |
| eurusd_london | test | 497 | 48.9 | -0.010 | -1.41 |
| eurusd_london | y2025 | 176 | 52.8 | -0.016 | -1.08 |
| eurusd_london | y2026 | 96 | 45.8 | -0.011 | -0.86 |
| eurgbp_london | dev | 1327 | 50.3 | 0.005 | 0.56 |
| eurgbp_london | test | 419 | 51.3 | -0.003 | -0.37 |
| eurgbp_london | y2025 | 185 | 53.0 | 0.003 | 0.24 |
| eurgbp_london | y2026 | 62 | 53.2 | 0.015 | 0.97 |
| usdcad_morning | dev | 1268 | 49.5 | 0.002 | 0.31 |
| usdcad_morning | test | 408 | 47.8 | -0.018 | -2.27 |
| usdcad_morning | y2025 | 130 | 38.5 | -0.042 | -3.44 |
| usdcad_morning | y2026 | 115 | 53.9 | -0.008 | -0.55 |
| nzdcad_night | dev | 1440 | 50.8 | 0.002 | 0.17 |
| nzdcad_night | test | 419 | 40.6 | -0.071 | -4.13 |
| nzdcad_night | y2025 | 106 | 41.5 | -0.081 | -2.36 |
| nzdcad_night | y2026 | 115 | 41.7 | -0.044 | -1.42 |
| bounce | dev | 729 | 63.1 | 0.144 | 2.53 |
| bounce | test | 269 | 59.5 | 0.224 | 2.48 |
| bounce | y2025 | 75 | 62.7 | 0.351 | 1.81 |
| bounce | y2026 | 62 | 50.0 | -0.014 | -0.07 |
| down3 | dev | 129 | 68.2 | 0.492 | 2.54 |
| down3 | test | 43 | 67.4 | 0.581 | 2.21 |
| down3 | y2025 | 9 | 66.7 | 0.260 | 0.29 |
| down3 | y2026 | 13 | 46.2 | 0.211 | 0.54 |

### Account six: {'us100_night': 0.59, 'gold_london': 0.57, 'eurusd_london': 1.31, 'eurgbp_london': 1.15, 'usdcad_morning': 1.66, 'nzdcad_night': 0.7}

- dev: {'total_pct': 106.7, 'per_year_pct': 6.8, 'worst_drop_pct': -18.4, 'sharpe': 0.7, 't': 2.31, 'losing_months': {2012: 6, 2013: 5, 2014: 4, 2015: 3, 2016: 6, 2017: 6, 2018: 7, 2019: 6, 2020: 7, 2021: 5, 2022: 5}}, trades 9483, win 51.5%, weeks with a trade 574
- test: {'total_pct': -45.7, 'per_year_pct': -14.4, 'worst_drop_pct': -48.8, 'sharpe': -1.79, 't': -3.55, 'losing_months': {2023: 10, 2024: 8, 2025: 10, 2026: 7}}, trades 3086, win 48.2%, weeks with a trade 202
- y2025: {'total_pct': -25.1, 'per_year_pct': -25.1, 'worst_drop_pct': -25.9, 'sharpe': -3.26, 't': -3.26, 'losing_months': {2025: 10}}, trades 930, win 47.8%, weeks with a trade 53
- y2026: {'total_pct': -5.4, 'per_year_pct': -5.9, 'worst_drop_pct': -11.6, 'sharpe': -0.65, 't': -0.63, 'losing_months': {2026: 7}}, trades 731, win 49.4%, weeks with a trade 46

### Account six_plus_dips: {'us100_night': 0.59, 'gold_london': 0.57, 'eurusd_london': 1.31, 'eurgbp_london': 1.15, 'usdcad_morning': 1.66, 'nzdcad_night': 0.7, 'bounce': 0.25, 'down3': 0.45}

- dev: {'total_pct': 252.0, 'per_year_pct': 12.1, 'worst_drop_pct': -14.9, 'sharpe': 1.08, 't': 3.6, 'losing_months': {2012: 5, 2013: 6, 2014: 3, 2015: 2, 2016: 5, 2017: 4, 2018: 6, 2019: 2, 2020: 5, 2021: 3, 2022: 5}}, trades 10341, win 52.6%, weeks with a trade 574
- test: {'total_pct': -29.6, 'per_year_pct': -8.6, 'worst_drop_pct': -35.8, 'sharpe': -0.98, 't': -1.94, 'losing_months': {2023: 6, 2024: 6, 2025: 7, 2026: 7}}, trades 3398, win 49.3%, weeks with a trade 202
- y2025: {'total_pct': -18.5, 'per_year_pct': -18.5, 'worst_drop_pct': -21.1, 'sharpe': -1.95, 't': -1.95, 'losing_months': {2025: 7}}, trades 1014, win 49.1%, weeks with a trade 53
- y2026: {'total_pct': -4.6, 'per_year_pct': -5.0, 'worst_drop_pct': -12.1, 'sharpe': -0.65, 't': -0.62, 'losing_months': {2026: 7}}, trades 806, win 49.4%, weeks with a trade 46

END OF ROUND
