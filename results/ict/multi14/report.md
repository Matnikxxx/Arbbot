# ROUND 13

Round 14, pre-registered 2026-12-27 before its results. Round 13's down3 rule passed on US100/US500 (2019-2026: 123 trades, 79.7% wins, t 3.88). Here: does it hold elsewhere, and can it trade more often? down3 unchanged on seven other index markets, and down2 (two lower closes) on all; a market or variant joins with t >= 1.65, 60% wins and a positive average on 2011-2018. Only then 2019-2026 is read. Separately (down3_check.json): down3 unchanged on SPY, QQQ, DIA and IWM daily bars before 2011, and on SPY and QQQ five-minute bars in 2026. Cumulative trials 373. [Experimental]

| Component | Group | Dev summary | Before costs, average % | Weeks with a trade % | Markets ahead |
|---|---|---|---|---|---|
| down3 | index | {'trades': 134, 'win_pct': 70.9, 'avg_trade_pct': 0.3, 'avg_win_pct': 0.97, 'avg_loss_pct': -1.33, 'worst_pct': -6.7, 't': 2.07} | 0.423 | 23.0 | 2/2 |
| down3 | GRXEUR | {'trades': 60, 'win_pct': 71.7, 'avg_trade_pct': 0.303, 'avg_win_pct': 1.13, 'avg_loss_pct': -1.8, 'worst_pct': -5.4, 't': 1.38} | 0.410 | 14.0 | 1/1 |
| down3 | UKXGBP | {'trades': 50, 'win_pct': 72.0, 'avg_trade_pct': 0.321, 'avg_win_pct': 0.74, 'avg_loss_pct': -0.75, 'worst_pct': -3.9, 't': 2.28} | 0.434 | 12.0 | 1/1 |
| down3 | JPXJPY | 29 trades: too few | | | |
| down3 | FRXEUR | {'trades': 54, 'win_pct': 74.1, 'avg_trade_pct': 0.364, 'avg_win_pct': 1.04, 'avg_loss_pct': -1.57, 'worst_pct': -5.6, 't': 1.84} | 0.491 | 13.0 | 1/1 |
| down3 | ETXEUR | {'trades': 30, 'win_pct': 63.3, 'avg_trade_pct': 0.093, 'avg_win_pct': 1.39, 'avg_loss_pct': -2.14, 'worst_pct': -7.6, 't': 0.23} | 0.301 | 7.0 | 1/1 |
| down3 | AUXAUD | {'trades': 42, 'win_pct': 78.6, 'avg_trade_pct': 0.294, 'avg_win_pct': 0.87, 'avg_loss_pct': -1.82, 'worst_pct': -4.8, 't': 1.31} | 0.455 | 10.0 | 1/1 |
| down3 | HKXHKD | {'trades': 43, 'win_pct': 62.8, 'avg_trade_pct': -0.333, 'avg_win_pct': 0.96, 'avg_loss_pct': -2.51, 'worst_pct': -5.8, 't': -1.0} | -0.159 | 10.0 | 0/1 |
| down2 | index | {'trades': 289, 'win_pct': 72.3, 'avg_trade_pct': 0.098, 'avg_win_pct': 0.74, 'avg_loss_pct': -1.59, 'worst_pct': -7.2, 't': 0.88} | 0.223 | 44.0 | 2/2 |
| down2 | GRXEUR | {'trades': 128, 'win_pct': 67.2, 'avg_trade_pct': -0.147, 'avg_win_pct': 0.88, 'avg_loss_pct': -2.25, 'worst_pct': -8.5, 't': -0.82} | -0.036 | 30.0 | 0/1 |
| down2 | UKXGBP | {'trades': 125, 'win_pct': 67.2, 'avg_trade_pct': 0.149, 'avg_win_pct': 0.68, 'avg_loss_pct': -0.95, 'worst_pct': -4.3, 't': 1.55} | 0.258 | 28.0 | 1/1 |
| down2 | JPXJPY | {'trades': 61, 'win_pct': 57.4, 'avg_trade_pct': -0.028, 'avg_win_pct': 1.31, 'avg_loss_pct': -1.83, 'worst_pct': -8.4, 't': -0.1} | 0.147 | 14.0 | 0/1 |
| down2 | FRXEUR | {'trades': 126, 'win_pct': 73.0, 'avg_trade_pct': 0.066, 'avg_win_pct': 0.78, 'avg_loss_pct': -1.87, 'worst_pct': -6.5, 't': 0.49} | 0.194 | 30.0 | 1/1 |
| down2 | ETXEUR | {'trades': 59, 'win_pct': 55.9, 'avg_trade_pct': -0.311, 'avg_win_pct': 1.29, 'avg_loss_pct': -2.35, 'worst_pct': -9.7, 't': -0.98} | -0.099 | 14.0 | 0/1 |
| down2 | AUXAUD | {'trades': 91, 'win_pct': 60.4, 'avg_trade_pct': 0.042, 'avg_win_pct': 0.83, 'avg_loss_pct': -1.16, 'worst_pct': -6.6, 't': 0.28} | 0.204 | 21.0 | 1/1 |
| down2 | HKXHKD | {'trades': 100, 'win_pct': 70.0, 'avg_trade_pct': -0.075, 'avg_win_pct': 0.92, 'avg_loss_pct': -2.41, 'worst_pct': -9.5, 't': -0.35} | 0.077 | 23.0 | 0/1 |

Qualified on dev: [('down3', 'index'), ('down3', 'UKXGBP'), ('down3', 'FRXEUR')]

| Component | Period | Summary | Weeks with a trade % |
|---|---|---|---|
| down3 index | dev | {'trades': 134, 'win_pct': 70.9, 'avg_trade_pct': 0.3, 'avg_win_pct': 0.97, 'avg_loss_pct': -1.33, 'worst_pct': -6.7, 't': 2.07} | 23.0 |
| down3 index | test | {'trades': 134, 'win_pct': 79.9, 'avg_trade_pct': 0.788, 'avg_win_pct': 1.42, 'avg_loss_pct': -1.72, 'worst_pct': -6.8, 't': 4.1} | 21.0 |
| down3 index | y2026 | {'trades': 24, 'win_pct': 83.3, 'avg_trade_pct': 0.958, 'avg_win_pct': 1.22, 'avg_loss_pct': -0.33, 'worst_pct': -0.5, 't': 3.89} | 29.0 |
| down3 UKXGBP | dev | {'trades': 50, 'win_pct': 72.0, 'avg_trade_pct': 0.321, 'avg_win_pct': 0.74, 'avg_loss_pct': -0.75, 'worst_pct': -3.9, 't': 2.28} | 12.0 |
| down3 UKXGBP | test | {'trades': 67, 'win_pct': 64.2, 'avg_trade_pct': -0.027, 'avg_win_pct': 0.74, 'avg_loss_pct': -1.4, 'worst_pct': -4.7, 't': -0.16} | 16.0 |
| down3 UKXGBP | y2026 | {'trades': 10, 'win_pct': 70.0, 'avg_trade_pct': 0.375, 'avg_win_pct': 1.01, 'avg_loss_pct': -1.1, 'worst_pct': -1.4, 't': 0.92} | 17.0 |
| down3 FRXEUR | dev | {'trades': 54, 'win_pct': 74.1, 'avg_trade_pct': 0.364, 'avg_win_pct': 1.04, 'avg_loss_pct': -1.57, 'worst_pct': -5.6, 't': 1.84} | 13.0 |
| down3 FRXEUR | test | {'trades': 65, 'win_pct': 72.3, 'avg_trade_pct': 0.087, 'avg_win_pct': 0.96, 'avg_loss_pct': -2.2, 'worst_pct': -9.5, 't': 0.38} | 15.0 |
| down3 FRXEUR | y2026 | {'trades': 7, 'win_pct': 57.1, 'avg_trade_pct': -0.242, 'avg_win_pct': 0.94, 'avg_loss_pct': -1.82, 'worst_pct': -2.5, 't': -0.39} | 13.0 |
| ALL | dev | {'trades': 238, 'win_pct': 71.8, 'avg_trade_pct': 0.319, 'avg_win_pct': 0.94, 'avg_loss_pct': -1.26, 'worst_pct': -6.7, 't': 2.66} | 36.0 |
| ALL | test | {'trades': 266, 'win_pct': 74.1, 'avg_trade_pct': 0.411, 'avg_win_pct': 1.16, 'avg_loss_pct': -1.73, 'worst_pct': -9.5, 't': 3.05} | 40.0 |
| ALL | y2026 | {'trades': 41, 'win_pct': 75.6, 'avg_trade_pct': 0.611, 'avg_win_pct': 1.13, 'avg_loss_pct': -1.01, 'worst_pct': -2.5, 't': 2.64} | 48.0 |

| Year | Trades | Sum of trade results % | Win % |
|---|---|---|---|
| 2012 | 41 | 20.48 | 76 |
| 2013 | 38 | 23.10 | 82 |
| 2014 | 24 | 8.40 | 62 |
| 2015 | 33 | 2.10 | 61 |
| 2016 | 24 | 2.09 | 62 |
| 2017 | 43 | 21.74 | 86 |
| 2018 | 35 | -1.97 | 63 |
| 2019 | 29 | 3.84 | 76 |
| 2020 | 16 | -5.65 | 62 |
| 2021 | 47 | 45.27 | 85 |
| 2022 | 19 | -3.77 | 63 |
| 2023 | 25 | 11.49 | 56 |
| 2024 | 44 | 33.89 | 80 |
| 2025 | 43 | -1.84 | 72 |
| 2026 | 43 | 26.15 | 77 |

| Month | Trades | Sum of trade results % | Win % |
|---|---|---|---|
| 2026-01 | 4 | -0.94 | 75 |
| 2026-02 | 4 | 6.02 | 100 |
| 2026-03 | 6 | 4.37 | 83 |
| 2026-04 | 1 | -1.17 | 0 |
| 2026-05 | 3 | 4.18 | 100 |
| 2026-06 | 6 | 7.64 | 100 |
| 2026-07 | 4 | 3.51 | 75 |
| 2026-08 | 4 | -3.50 | 25 |
| 2026-09 | 8 | 5.12 | 88 |
| 2026-10 | 1 | -0.43 | 0 |
| 2026-11 | 2 | 1.34 | 50 |
