# IFVG ROUND

Rounds 23 to 25, frozen 2026-12-27 before any inversion-gap result from 2023 on was read. Chosen on US100 2011-2022 from 34176 parameter sets (6,912 of the video model with tweaks, 13,440 of our own mix, 13,824 with a weak-day bias), so a dev t of 2.6 to 3.6 is expected from luck alone. T1: video model with tweaks. T2: our trend mix with runners. T3: weak-day longs. bounce and down3: the saved rules of cards 27 and 25 on US100 at the next open; their years from 2019 have been seen before. Sizes: equal monthly volatility on 2012-2022. Pass: t >= 1.65 on 2023 to 2026-11-13 for each rule, and for the account. [Experimental]

Data 2010-11-14 to 2026-11-13.

## Costs x1

| Part | Period | Result (R a trade; % of the position for bounce and down3) |
|---|---|---|
| T1 | dev | {'trades': 1339, 'win_pct': 46.6, 'not_losing_pct': 48.5, 'avg': 0.074, 't': 2.3, 'per_week': 2.33} |
| T1 | test | {'trades': 473, 'win_pct': 41.6, 'not_losing_pct': 44.6, 'avg': -0.037, 't': -0.69, 'per_week': 2.34} |
| T1 | y2025 | {'trades': 142, 'win_pct': 37.3, 'not_losing_pct': 40.8, 'avg': -0.153, 't': -1.63, 'per_week': 2.73} |
| T1 | y2026 | {'trades': 114, 'win_pct': 39.5, 'not_losing_pct': 42.1, 'avg': -0.096, 't': -0.92, 'per_week': 2.53} |
| T2 | dev | {'trades': 1386, 'win_pct': 26.0, 'not_losing_pct': 48.6, 'avg': 0.187, 't': 3.39, 'per_week': 2.42} |
| T2 | test | {'trades': 439, 'win_pct': 24.4, 'not_losing_pct': 49.0, 'avg': 0.064, 't': 0.74, 'per_week': 2.18} |
| T2 | y2025 | {'trades': 126, 'win_pct': 28.6, 'not_losing_pct': 57.1, 'avg': 0.135, 't': 0.98, 'per_week': 2.42} |
| T2 | y2026 | {'trades': 119, 'win_pct': 21.8, 'not_losing_pct': 45.4, 'avg': 0.028, 't': 0.16, 'per_week': 2.64} |
| T3 | dev | {'trades': 632, 'win_pct': 42.2, 'not_losing_pct': 59.7, 'avg': 0.182, 't': 3.25, 'per_week': 1.1} |
| T3 | test | {'trades': 196, 'win_pct': 35.7, 'not_losing_pct': 61.7, 'avg': 0.084, 't': 0.97, 'per_week': 0.97} |
| T3 | y2025 | {'trades': 50, 'win_pct': 50.0, 'not_losing_pct': 64.0, 'avg': 0.202, 't': 1.21, 'per_week': 0.96} |
| T3 | y2026 | {'trades': 54, 'win_pct': 37.0, 'not_losing_pct': 63.0, 'avg': 0.197, 't': 1.11, 'per_week': 1.2} |
| bounce | dev | {'trades': 729, 'win_pct': 63.1, 'not_losing_pct': 63.1, 'avg': 0.144, 't': 2.53, 'per_week': 1.27} |
| bounce | test | {'trades': 269, 'win_pct': 59.5, 'not_losing_pct': 59.5, 'avg': 0.224, 't': 2.48, 'per_week': 1.33} |
| bounce | y2025 | {'trades': 75, 'win_pct': 62.7, 'not_losing_pct': 62.7, 'avg': 0.351, 't': 1.81, 'per_week': 1.44} |
| bounce | y2026 | {'trades': 62, 'win_pct': 50.0, 'not_losing_pct': 50.0, 'avg': -0.016, 't': -0.08, 'per_week': 1.37} |
| down3 | dev | {'trades': 129, 'win_pct': 68.2, 'not_losing_pct': 68.2, 'avg': 0.492, 't': 2.54, 'per_week': 0.22} |
| down3 | test | {'trades': 43, 'win_pct': 67.4, 'not_losing_pct': 67.4, 'avg': 0.581, 't': 2.21, 'per_week': 0.21} |
| down3 | y2025 | {'trades': 9, 'win_pct': 66.7, 'not_losing_pct': 66.7, 'avg': 0.26, 't': 0.29, 'per_week': 0.17} |
| down3 | y2026 | {'trades': 13, 'win_pct': 46.2, 'not_losing_pct': 46.2, 'avg': 0.211, 't': 0.54, 'per_week': 0.29} |

### Account all5: {'T1': 0.0025, 'T2': 0.0015, 'T3': 0.003, 'bounce': 0.25, 'down3': 0.45}

- dev: {'total_pct': 346.4, 'per_year_pct': 14.6, 'worst_drop_pct': -11.9, 'sharpe': 1.53, 't': 5.06, 'losing_months': {2012: 3, 2013: 4, 2014: 4, 2015: 5, 2016: 5, 2017: 5, 2018: 5, 2019: 3, 2020: 2, 2021: 1, 2022: 4}}
- test: {'total_pct': 35.3, 'per_year_pct': 8.0, 'worst_drop_pct': -7.2, 'sharpe': 1.19, 't': 2.36, 'losing_months': {2023: 3, 2024: 4, 2025: 4, 2026: 6}}
- y2025: {'total_pct': 8.9, 'per_year_pct': 8.9, 'worst_drop_pct': -4.6, 'sharpe': 1.47, 't': 1.47, 'losing_months': {2025: 4}}
- y2026: {'total_pct': 1.7, 'per_year_pct': 1.9, 'worst_drop_pct': -7.2, 'sharpe': 0.22, 't': 0.21, 'losing_months': {2026: 6}}

| Period | Account % |
|---|---|
| 2012 | 24.84 |
| 2013 | 5.13 |
| 2014 | 7.75 |
| 2015 | 9.89 |
| 2016 | 3.85 |
| 2017 | 11.56 |
| 2018 | 12.94 |
| 2019 | 22.21 |
| 2020 | 40.10 |
| 2021 | 16.04 |
| 2022 | 10.50 |
| 2023 | 14.81 |
| 2024 | 6.44 |
| 2025 | 8.89 |
| 2026 | 1.71 |

| Period | Account % |
|---|---|
| 2025-01 | 3.79 |
| 2025-02 | 0.72 |
| 2025-03 | -2.32 |
| 2025-04 | 3.13 |
| 2025-05 | -1.22 |
| 2025-06 | 0.95 |
| 2025-07 | 0.39 |
| 2025-08 | 2.15 |
| 2025-09 | -0.11 |
| 2025-10 | 1.05 |
| 2025-11 | -0.58 |
| 2025-12 | 0.77 |
| 2026-01 | 2.09 |
| 2026-02 | 0.67 |
| 2026-03 | -4.28 |
| 2026-04 | 5.48 |
| 2026-05 | 2.25 |
| 2026-06 | -3.26 |
| 2026-07 | -0.03 |
| 2026-08 | -1.87 |
| 2026-09 | -0.13 |
| 2026-10 | -0.23 |
| 2026-11 | 1.36 |

| Period | Account % |
|---|---|
| 2026-10-26/2026-11-01 | -0.45 |
| 2026-11-02/2026-11-08 | 0.09 |
| 2026-11-09/2026-11-15 | 1.27 |

### Account ifvg_only: {'T1': 0.0025, 'T2': 0.0015, 'T3': 0.003}

- dev: {'total_pct': 161.4, 'per_year_pct': 9.1, 'worst_drop_pct': -7.8, 'sharpe': 1.49, 't': 4.93, 'losing_months': {2012: 5, 2013: 6, 2014: 5, 2015: 6, 2016: 4, 2017: 5, 2018: 4, 2019: 4, 2020: 1, 2021: 4, 2022: 5}}
- test: {'total_pct': 4.4, 'per_year_pct': 1.1, 'worst_drop_pct': -8.4, 'sharpe': 0.25, 't': 0.49, 'losing_months': {2023: 5, 2024: 7, 2025: 6, 2026: 6}}
- y2025: {'total_pct': 0.0, 'per_year_pct': 0.0, 'worst_drop_pct': -5.1, 'sharpe': 0.05, 't': 0.05, 'losing_months': {2025: 6}}
- y2026: {'total_pct': 0.8, 'per_year_pct': 0.9, 'worst_drop_pct': -6.6, 'sharpe': 0.15, 't': 0.14, 'losing_months': {2026: 6}}

| Period | Account % |
|---|---|
| 2012 | 12.73 |
| 2013 | -1.78 |
| 2014 | 1.20 |
| 2015 | 6.16 |
| 2016 | 6.42 |
| 2017 | 6.72 |
| 2018 | 13.46 |
| 2019 | 15.82 |
| 2020 | 28.91 |
| 2021 | 8.84 |
| 2022 | 4.97 |
| 2023 | 4.06 |
| 2024 | -0.54 |
| 2025 | 0.03 |
| 2026 | 0.83 |

| Period | Account % |
|---|---|
| 2025-01 | 0.61 |
| 2025-02 | 0.89 |
| 2025-03 | -0.66 |
| 2025-04 | 0.01 |
| 2025-05 | -2.24 |
| 2025-06 | -0.23 |
| 2025-07 | -0.53 |
| 2025-08 | 1.97 |
| 2025-09 | -0.48 |
| 2025-10 | 0.39 |
| 2025-11 | -0.04 |
| 2025-12 | 0.38 |
| 2026-01 | 1.47 |
| 2026-02 | -0.16 |
| 2026-03 | -2.77 |
| 2026-04 | 3.33 |
| 2026-05 | 1.48 |
| 2026-06 | -2.18 |
| 2026-07 | -0.52 |
| 2026-08 | -2.46 |
| 2026-09 | -0.29 |
| 2026-10 | 0.05 |
| 2026-11 | 3.11 |

| Period | Account % |
|---|---|
| 2026-10-26/2026-11-01 | -0.89 |
| 2026-11-02/2026-11-08 | 0.56 |
| 2026-11-09/2026-11-15 | 2.54 |

## Costs x2

| Part | Period | Result (R a trade; % of the position for bounce and down3) |
|---|---|---|
| T1 | dev | {'trades': 1311, 'win_pct': 46.8, 'not_losing_pct': 48.8, 'avg': 0.047, 't': 1.45, 'per_week': 2.28} |
| T1 | test | {'trades': 469, 'win_pct': 41.4, 'not_losing_pct': 44.3, 'avg': -0.074, 't': -1.39, 'per_week': 2.33} |
| T1 | y2025 | {'trades': 139, 'win_pct': 37.4, 'not_losing_pct': 41.0, 'avg': -0.176, 't': -1.84, 'per_week': 2.67} |
| T1 | y2026 | {'trades': 114, 'win_pct': 38.6, 'not_losing_pct': 41.2, 'avg': -0.15, 't': -1.44, 'per_week': 2.53} |
| T2 | dev | {'trades': 1336, 'win_pct': 26.9, 'not_losing_pct': 49.0, 'avg': 0.159, 't': 2.99, 'per_week': 2.33} |
| T2 | test | {'trades': 436, 'win_pct': 24.3, 'not_losing_pct': 48.4, 'avg': 0.031, 't': 0.35, 'per_week': 2.16} |
| T2 | y2025 | {'trades': 125, 'win_pct': 28.0, 'not_losing_pct': 56.8, 'avg': 0.101, 't': 0.73, 'per_week': 2.4} |
| T2 | y2026 | {'trades': 119, 'win_pct': 21.8, 'not_losing_pct': 44.5, 'avg': -0.012, 't': -0.06, 'per_week': 2.64} |
| T3 | dev | {'trades': 628, 'win_pct': 42.2, 'not_losing_pct': 59.2, 'avg': 0.161, 't': 2.87, 'per_week': 1.09} |
| T3 | test | {'trades': 196, 'win_pct': 35.2, 'not_losing_pct': 60.2, 'avg': 0.054, 't': 0.63, 'per_week': 0.97} |
| T3 | y2025 | {'trades': 50, 'win_pct': 48.0, 'not_losing_pct': 64.0, 'avg': 0.18, 't': 1.08, 'per_week': 0.96} |
| T3 | y2026 | {'trades': 54, 'win_pct': 37.0, 'not_losing_pct': 61.1, 'avg': 0.158, 't': 0.88, 'per_week': 1.2} |
| bounce | dev | {'trades': 729, 'win_pct': 63.1, 'not_losing_pct': 63.1, 'avg': 0.144, 't': 2.53, 'per_week': 1.27} |
| bounce | test | {'trades': 269, 'win_pct': 59.5, 'not_losing_pct': 59.5, 'avg': 0.224, 't': 2.48, 'per_week': 1.33} |
| bounce | y2025 | {'trades': 75, 'win_pct': 62.7, 'not_losing_pct': 62.7, 'avg': 0.351, 't': 1.81, 'per_week': 1.44} |
| bounce | y2026 | {'trades': 62, 'win_pct': 50.0, 'not_losing_pct': 50.0, 'avg': -0.016, 't': -0.08, 'per_week': 1.37} |
| down3 | dev | {'trades': 129, 'win_pct': 68.2, 'not_losing_pct': 68.2, 'avg': 0.492, 't': 2.54, 'per_week': 0.22} |
| down3 | test | {'trades': 43, 'win_pct': 67.4, 'not_losing_pct': 67.4, 'avg': 0.581, 't': 2.21, 'per_week': 0.21} |
| down3 | y2025 | {'trades': 9, 'win_pct': 66.7, 'not_losing_pct': 66.7, 'avg': 0.26, 't': 0.29, 'per_week': 0.17} |
| down3 | y2026 | {'trades': 13, 'win_pct': 46.2, 'not_losing_pct': 46.2, 'avg': 0.211, 't': 0.54, 'per_week': 0.29} |

### Account all5: {'T1': 0.0025, 'T2': 0.0015, 'T3': 0.003, 'bounce': 0.25, 'down3': 0.45}

- dev: {'total_pct': 263.4, 'per_year_pct': 12.4, 'worst_drop_pct': -12.0, 'sharpe': 1.34, 't': 4.43, 'losing_months': {2012: 3, 2013: 5, 2014: 4, 2015: 5, 2016: 5, 2017: 5, 2018: 5, 2019: 3, 2020: 2, 2021: 1, 2022: 5}}
- test: {'total_pct': 24.6, 'per_year_pct': 5.8, 'worst_drop_pct': -8.9, 'sharpe': 0.87, 't': 1.72, 'losing_months': {2023: 4, 2024: 5, 2025: 4, 2026: 6}}
- y2025: {'total_pct': 7.1, 'per_year_pct': 7.1, 'worst_drop_pct': -4.7, 'sharpe': 1.18, 't': 1.18, 'losing_months': {2025: 4}}
- y2026: {'total_pct': -1.2, 'per_year_pct': -1.3, 'worst_drop_pct': -8.9, 'sharpe': -0.12, 't': -0.11, 'losing_months': {2026: 6}}

### Account ifvg_only: {'T1': 0.0025, 'T2': 0.0015, 'T3': 0.003}

- dev: {'total_pct': 112.8, 'per_year_pct': 7.1, 'worst_drop_pct': -9.8, 'sharpe': 1.2, 't': 3.99, 'losing_months': {2012: 6, 2013: 6, 2014: 6, 2015: 6, 2016: 6, 2017: 4, 2018: 4, 2019: 4, 2020: 1, 2021: 4, 2022: 5}}
- test: {'total_pct': -3.9, 'per_year_pct': -1.0, 'worst_drop_pct': -11.6, 'sharpe': -0.18, 't': -0.35, 'losing_months': {2023: 6, 2024: 7, 2025: 6, 2026: 7}}
- y2025: {'total_pct': -1.6, 'per_year_pct': -1.6, 'worst_drop_pct': -5.8, 'sharpe': -0.41, 't': -0.41, 'losing_months': {2025: 6}}
- y2026: {'total_pct': -2.1, 'per_year_pct': -2.3, 'worst_drop_pct': -8.4, 'sharpe': -0.29, 't': -0.28, 'losing_months': {2026: 7}}

END OF ROUND
