# ROUND 13

Round 13, pre-registered 2026-12-27 before its results. The user dropped the index dip rule because 2026 was flat, and asked for forex or indices, 60% wins, a trade most weeks and a profit in 2026. 14 component tests (6 on US100/US500, 4 weekend-gap settings each on forex and on indices). A component qualifies on 2011-2018 with t >= 2 (weekly sums), 60% wins, a positive average and most of its markets ahead; one per idea and group. Only then are 2019-2026 and 2026 read. 2026 is a condition checked last, never used to choose settings. The US indices' test years were seen under other rules. Cumulative trials 364. [Experimental]

| Component | Group | Dev summary | Before costs, average % | Weeks with a trade % | Markets ahead |
|---|---|---|---|---|---|
| weak_close | index | {'trades': 298, 'win_pct': 67.4, 'avg_trade_pct': 0.18, 'avg_win_pct': 0.92, 'avg_loss_pct': -1.36, 'worst_pct': -7.3, 't': 1.68} | 0.316 | 45.0 | 2/2 |
| down3 | index | {'trades': 134, 'win_pct': 70.9, 'avg_trade_pct': 0.3, 'avg_win_pct': 0.97, 'avg_loss_pct': -1.33, 'worst_pct': -6.7, 't': 2.07} | 0.423 | 23.0 | 2/2 |
| monday | index | {'trades': 248, 'win_pct': 72.6, 'avg_trade_pct': 0.095, 'avg_win_pct': 0.57, 'avg_loss_pct': -1.17, 'worst_pct': -4.5, 't': 1.15} | 0.175 | 37.0 | 2/2 |
| month_turn | index | {'trades': 175, 'win_pct': 53.7, 'avg_trade_pct': 0.043, 'avg_win_pct': 1.38, 'avg_loss_pct': -1.51, 'worst_pct': -6.1, 't': 0.21} | 0.198 | 22.0 | 1/2 |
| open_gap0.1 | index | {'trades': 1011, 'win_pct': 66.4, 'avg_trade_pct': -0.01, 'avg_win_pct': 0.29, 'avg_loss_pct': -0.6, 'worst_pct': -2.4, 't': -0.44} | 0.041 | 75.0 | 0/2 |
| open_gap0.3 | index | {'trades': 552, 'win_pct': 58.5, 'avg_trade_pct': 0.006, 'avg_win_pct': 0.43, 'avg_loss_pct': -0.6, 'worst_pct': -2.4, 't': 0.15} | 0.058 | 56.0 | 1/2 |
| weekend_gap0.1_stop1.5 | fx | {'trades': 1862, 'win_pct': 57.9, 'avg_trade_pct': -0.024, 'avg_win_pct': 0.15, 'avg_loss_pct': -0.27, 'worst_pct': -1.5, 't': -2.6} | 0.009 | 95.0 | 0/9 |
| weekend_gap0.1_stop1.5 | index | {'trades': 367, 'win_pct': 64.9, 'avg_trade_pct': -0.013, 'avg_win_pct': 0.28, 'avg_loss_pct': -0.55, 'worst_pct': -3.9, 't': -0.33} | 0.049 | 48.0 | 1/2 |
| weekend_gap0.1_stop3.0 | fx | {'trades': 1862, 'win_pct': 69.0, 'avg_trade_pct': -0.012, 'avg_win_pct': 0.14, 'avg_loss_pct': -0.36, 'worst_pct': -1.5, 't': -1.26} | 0.017 | 95.0 | 2/9 |
| weekend_gap0.1_stop3.0 | index | {'trades': 367, 'win_pct': 71.7, 'avg_trade_pct': -0.01, 'avg_win_pct': 0.27, 'avg_loss_pct': -0.72, 'worst_pct': -4.7, 't': -0.23} | 0.045 | 48.0 | 1/2 |
| weekend_gap0.25_stop1.5 | fx | {'trades': 596, 'win_pct': 58.7, 'avg_trade_pct': 0.004, 'avg_win_pct': 0.26, 'avg_loss_pct': -0.37, 'worst_pct': -1.5, 't': 0.15} | 0.033 | 57.0 | 5/9 |
| weekend_gap0.25_stop1.5 | index | {'trades': 138, 'win_pct': 65.2, 'avg_trade_pct': 0.023, 'avg_win_pct': 0.46, 'avg_loss_pct': -0.8, 'worst_pct': -3.9, 't': 0.26} | 0.084 | 20.0 | 2/2 |
| weekend_gap0.25_stop3.0 | fx | {'trades': 596, 'win_pct': 62.1, 'avg_trade_pct': 0.013, 'avg_win_pct': 0.26, 'avg_loss_pct': -0.39, 'worst_pct': -1.5, 't': 0.55} | 0.040 | 57.0 | 5/9 |
| weekend_gap0.25_stop3.0 | index | {'trades': 138, 'win_pct': 68.1, 'avg_trade_pct': 0.05, 'avg_win_pct': 0.46, 'avg_loss_pct': -0.84, 'worst_pct': -4.7, 't': 0.5} | 0.103 | 20.0 | 2/2 |

Qualified on dev: [('down3', 'index')]

| Component | Period | Summary | Weeks with a trade % |
|---|---|---|---|
| down3 index | dev | {'trades': 134, 'win_pct': 70.9, 'avg_trade_pct': 0.3, 'avg_win_pct': 0.97, 'avg_loss_pct': -1.33, 'worst_pct': -6.7, 't': 2.07} | 23.0 |
| down3 index | test | {'trades': 123, 'win_pct': 79.7, 'avg_trade_pct': 0.801, 'avg_win_pct': 1.45, 'avg_loss_pct': -1.74, 'worst_pct': -6.8, 't': 3.88} | 19.0 |
| down3 index | y2026 | {'trades': 20, 'win_pct': 85.0, 'avg_trade_pct': 1.011, 'avg_win_pct': 1.24, 'avg_loss_pct': -0.29, 'worst_pct': -0.4, 't': 3.41} | 25.0 |
| ALL | dev | {'trades': 134, 'win_pct': 70.9, 'avg_trade_pct': 0.3, 'avg_win_pct': 0.97, 'avg_loss_pct': -1.33, 'worst_pct': -6.7, 't': 2.07} | 23.0 |
| ALL | test | {'trades': 123, 'win_pct': 79.7, 'avg_trade_pct': 0.801, 'avg_win_pct': 1.45, 'avg_loss_pct': -1.74, 'worst_pct': -6.8, 't': 3.88} | 19.0 |
| ALL | y2026 | {'trades': 20, 'win_pct': 85.0, 'avg_trade_pct': 1.011, 'avg_win_pct': 1.24, 'avg_loss_pct': -0.29, 'worst_pct': -0.4, 't': 3.41} | 25.0 |

| Year | Trades | Sum of trade results % | Win % |
|---|---|---|---|
| 2012 | 26 | 9.25 | 69 |
| 2013 | 20 | 13.71 | 85 |
| 2014 | 13 | 8.92 | 77 |
| 2015 | 21 | -2.22 | 52 |
| 2016 | 11 | -6.77 | 45 |
| 2017 | 20 | 11.24 | 90 |
| 2018 | 23 | 6.12 | 70 |
| 2019 | 9 | 4.91 | 78 |
| 2020 | 10 | -3.10 | 60 |
| 2021 | 23 | 33.42 | 91 |
| 2022 | 4 | -6.89 | 50 |
| 2023 | 14 | 17.09 | 64 |
| 2024 | 21 | 31.83 | 95 |
| 2025 | 20 | -0.04 | 70 |
| 2026 | 22 | 21.34 | 86 |

| Month | Trades | Sum of trade results % | Win % |
|---|---|---|---|
| 2026-01 | 2 | 1.12 | 100 |
| 2026-02 | 4 | 6.02 | 100 |
| 2026-05 | 2 | 2.46 | 100 |
| 2026-06 | 3 | 4.06 | 100 |
| 2026-07 | 3 | 2.28 | 67 |
| 2026-08 | 2 | -0.24 | 50 |
| 2026-09 | 5 | 6.07 | 100 |
| 2026-10 | 1 | -0.43 | 0 |
