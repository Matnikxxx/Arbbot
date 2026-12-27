# INDEX DIP

Round 12, pre-registered 2026-12-27 before its results. User wants forex or indices, not ETFs. The ETF Dip rule (card 24) unchanged on index one-minute bars with CFD costs: assumed spread, half a spread of slippage, 6% a year overnight financing. Two timings: one minute after the next open, or 10 minutes before the close. Timing chosen on 2011-2018 for US100 and US500 together (higher t); a non-US index joins only if on 2011-2018 its average is positive with t >= 1.65. Test 2019-01 onward, passed with t >= 1.65, 60% wins and a positive average. 2026 is reported, not used to choose. US100 and US500 were seen in round 11's cross-check with the open timing (positive), and the test years are not fresh for the dip idea. Cumulative trials 350. [Experimental]

| Market | Timing | Dev summary |
|---|---|---|
| NSXUSD | open | {'trades': 134, 'win_pct': 68.7, 'avg_trade_pct': 0.235, 'avg_win_pct': 0.98, 'avg_loss_pct': -1.4, 'worst_pct': -6.3, 't': 1.77} |
| NSXUSD | close | {'trades': 135, 'win_pct': 73.3, 'avg_trade_pct': 0.413, 'avg_win_pct': 1.08, 'avg_loss_pct': -1.43, 'worst_pct': -7.1, 't': 2.94} |
| SPXUSD | open | {'trades': 132, 'win_pct': 64.4, 'avg_trade_pct': 0.072, 'avg_win_pct': 0.78, 'avg_loss_pct': -1.2, 'worst_pct': -7.2, 't': 0.58} |
| SPXUSD | close | {'trades': 131, 'win_pct': 71.8, 'avg_trade_pct': 0.134, 'avg_win_pct': 0.76, 'avg_loss_pct': -1.45, 'worst_pct': -6.5, 't': 1.13} |
| GRXEUR | open | {'trades': 117, 'win_pct': 58.1, 'avg_trade_pct': -0.126, 'avg_win_pct': 1.23, 'avg_loss_pct': -2.0, 'worst_pct': -10.9, 't': -0.6} |
| GRXEUR | close | {'trades': 118, 'win_pct': 65.3, 'avg_trade_pct': -0.007, 'avg_win_pct': 1.14, 'avg_loss_pct': -2.17, 'worst_pct': -10.4, 't': -0.03} |
| UKXGBP | open | {'trades': 112, 'win_pct': 56.2, 'avg_trade_pct': -0.203, 'avg_win_pct': 0.57, 'avg_loss_pct': -1.19, 'worst_pct': -5.9, 't': -1.8} |
| UKXGBP | close | {'trades': 117, 'win_pct': 64.1, 'avg_trade_pct': 0.054, 'avg_win_pct': 0.76, 'avg_loss_pct': -1.21, 'worst_pct': -5.9, 't': 0.46} |
| JPXJPY | open | {'trades': 58, 'win_pct': 58.6, 'avg_trade_pct': 0.437, 'avg_win_pct': 1.73, 'avg_loss_pct': -1.4, 'worst_pct': -5.9, 't': 1.68} |
| JPXJPY | close | {'trades': 54, 'win_pct': 63.0, 'avg_trade_pct': 0.445, 'avg_win_pct': 2.11, 'avg_loss_pct': -2.38, 'worst_pct': -9.3, 't': 0.98} |
| FRXEUR | open | {'trades': 111, 'win_pct': 61.3, 'avg_trade_pct': -0.012, 'avg_win_pct': 0.99, 'avg_loss_pct': -1.6, 'worst_pct': -6.6, 't': -0.07} |
| FRXEUR | close | {'trades': 109, 'win_pct': 71.6, 'avg_trade_pct': 0.206, 'avg_win_pct': 1.0, 'avg_loss_pct': -1.8, 'worst_pct': -5.8, 't': 1.33} |
| ETXEUR | open | {'trades': 53, 'win_pct': 60.4, 'avg_trade_pct': -0.236, 'avg_win_pct': 1.31, 'avg_loss_pct': -2.59, 'worst_pct': -11.5, 't': -0.62} |
| ETXEUR | close | {'trades': 54, 'win_pct': 63.0, 'avg_trade_pct': 0.01, 'avg_win_pct': 1.44, 'avg_loss_pct': -2.42, 'worst_pct': -7.6, 't': 0.03} |
| AUXAUD | open | {'trades': 84, 'win_pct': 59.5, 'avg_trade_pct': 0.063, 'avg_win_pct': 0.95, 'avg_loss_pct': -1.24, 'worst_pct': -6.7, 't': 0.38} |
| AUXAUD | close | {'trades': 83, 'win_pct': 65.1, 'avg_trade_pct': 0.156, 'avg_win_pct': 0.94, 'avg_loss_pct': -1.3, 'worst_pct': -6.6, 't': 0.96} |
| HKXHKD | open | {'trades': 87, 'win_pct': 64.4, 'avg_trade_pct': -0.01, 'avg_win_pct': 1.2, 'avg_loss_pct': -2.19, 'worst_pct': -7.8, 't': -0.04} |
| HKXHKD | close | {'trades': 85, 'win_pct': 67.1, 'avg_trade_pct': -0.112, 'avg_win_pct': 1.0, 'avg_loss_pct': -2.37, 'worst_pct': -7.6, 't': -0.49} |

Core pooled on dev: {'open': {'trades': 266, 'win_pct': 66.5, 'avg_trade_pct': 0.154, 'avg_win_pct': 0.88, 'avg_loss_pct': -1.29, 'worst_pct': -7.2, 't': 1.35}, 'close': {'trades': 266, 'win_pct': 72.6, 'avg_trade_pct': 0.276, 'avg_win_pct': 0.92, 'avg_loss_pct': -1.44, 'worst_pct': -7.1, 't': 2.36}}
Chosen on dev: timing close, markets ['NSXUSD', 'SPXUSD']

| Set | Period | Summary | Before costs, average % | Weeks with a buy % | Account, 100% a position | Account, 50% a position |
|---|---|---|---|---|---|---|
| chosen | dev | {'trades': 266, 'win_pct': 72.6, 'avg_trade_pct': 0.276, 'avg_win_pct': 0.92, 'avg_loss_pct': -1.44, 'worst_pct': -7.1, 't': 2.36} | 0.403 | 40.0 | {'per_year_pct': 8.5, 'max_drawdown_pct': -19.6, 'sharpe': 0.65} | {'per_year_pct': 4.4, 'max_drawdown_pct': -10.0, 'sharpe': 0.65} |
| chosen | test | {'trades': 243, 'win_pct': 72.4, 'avg_trade_pct': 0.439, 'avg_win_pct': 1.26, 'avg_loss_pct': -1.72, 'worst_pct': -8.3, 't': 2.78} | 0.553 | 34.0 | {'per_year_pct': 12.4, 'max_drawdown_pct': -30.3, 'sharpe': 0.73} | {'per_year_pct': 6.5, 'max_drawdown_pct': -15.9, 'sharpe': 0.73} |
| chosen | y2026 | {'trades': 35, 'win_pct': 65.7, 'avg_trade_pct': 0.038, 'avg_win_pct': 0.95, 'avg_loss_pct': -1.71, 'worst_pct': -7.1, 't': 0.12} | 0.150 | 40.0 | {'per_year_pct': -0.8, 'max_drawdown_pct': -12.5, 'sharpe': 0.07} | {'per_year_pct': 0.2, 'max_drawdown_pct': -6.4, 'sharpe': 0.07} |
| NSXUSD | dev | {'trades': 135, 'win_pct': 73.3, 'avg_trade_pct': 0.413, 'avg_win_pct': 1.08, 'avg_loss_pct': -1.43, 'worst_pct': -7.1, 't': 2.94} | 0.550 | 30.0 | {'per_year_pct': 6.9, 'max_drawdown_pct': -12.3, 'sharpe': 0.84} | {'per_year_pct': 3.5, 'max_drawdown_pct': -6.2, 'sharpe': 0.84} |
| NSXUSD | test | {'trades': 120, 'win_pct': 72.5, 'avg_trade_pct': 0.446, 'avg_win_pct': 1.43, 'avg_loss_pct': -2.15, 'worst_pct': -7.7, 't': 2.26} | 0.554 | 28.0 | {'per_year_pct': 6.1, 'max_drawdown_pct': -23.7, 'sharpe': 0.52} | {'per_year_pct': 3.2, 'max_drawdown_pct': -12.2, 'sharpe': 0.52} |
| NSXUSD | y2026 | {'trades': 16, 'win_pct': 62.5, 'avg_trade_pct': -0.403, 'avg_win_pct': 1.05, 'avg_loss_pct': -2.82, 'worst_pct': -7.1, 't': -0.78} | -0.286 | 29.0 | {'per_year_pct': -8.3, 'max_drawdown_pct': -11.9, 'sharpe': -0.48} | {'per_year_pct': -4.0, 'max_drawdown_pct': -5.9, 'sharpe': -0.48} |
| SPXUSD | dev | {'trades': 131, 'win_pct': 71.8, 'avg_trade_pct': 0.134, 'avg_win_pct': 0.76, 'avg_loss_pct': -1.45, 'worst_pct': -6.5, 't': 1.13} | 0.250 | 31.0 | {'per_year_pct': 2.0, 'max_drawdown_pct': -12.3, 'sharpe': 0.33} | {'per_year_pct': 1.0, 'max_drawdown_pct': -6.2, 'sharpe': 0.33} |
| SPXUSD | test | {'trades': 123, 'win_pct': 72.4, 'avg_trade_pct': 0.432, 'avg_win_pct': 1.1, 'avg_loss_pct': -1.3, 'worst_pct': -8.3, 't': 2.83} | 0.553 | 28.0 | {'per_year_pct': 6.6, 'max_drawdown_pct': -11.1, 'sharpe': 0.83} | {'per_year_pct': 3.3, 'max_drawdown_pct': -5.6, 'sharpe': 0.83} |
| SPXUSD | y2026 | {'trades': 19, 'win_pct': 68.4, 'avg_trade_pct': 0.409, 'avg_win_pct': 0.87, 'avg_loss_pct': -0.59, 'worst_pct': -2.6, 't': 2.01} | 0.517 | 35.0 | {'per_year_pct': 9.0, 'max_drawdown_pct': -6.5, 'sharpe': 1.01} | {'per_year_pct': 4.5, 'max_drawdown_pct': -3.3, 'sharpe': 1.01} |

Passed the test: True. Ahead in 2026: True

| Year | Account %, 100% a position | Trades sold | Wins |
|---|---|---|---|
| 2011 | 7.76 | 3 | 3 |
| 2012 | 10.67 | 38 | 25 |
| 2013 | 25.18 | 41 | 38 |
| 2014 | 16.64 | 44 | 33 |
| 2015 | -1.05 | 42 | 24 |
| 2016 | -3.82 | 29 | 20 |
| 2017 | 19.98 | 36 | 29 |
| 2018 | -3.48 | 33 | 21 |
| 2019 | 10.10 | 28 | 20 |
| 2020 | 6.83 | 30 | 22 |
| 2021 | 25.15 | 44 | 31 |
| 2022 | -15.81 | 6 | 1 |
| 2023 | 26.25 | 22 | 18 |
| 2024 | 36.58 | 44 | 34 |
| 2025 | 16.56 | 32 | 25 |
| 2026 | 0.70 | 37 | 25 |

| Month | Account %, 100% a position | Trades sold | Wins |
|---|---|---|---|
| 2026-01 | 1.05 | 4 | 3 |
| 2026-02 | 0.13 | 4 | 3 |
| 2026-03 | -7.97 | 3 | 2 |
| 2026-04 | 0.54 | 1 | 0 |
| 2026-05 | 1.89 | 2 | 2 |
| 2026-06 | 2.28 | 4 | 3 |
| 2026-07 | 3.46 | 6 | 4 |
| 2026-08 | -1.23 | 2 | 0 |
| 2026-09 | 4.52 | 5 | 5 |
| 2026-10 | -4.77 | 3 | 1 |
| 2026-11 | 1.48 | 3 | 2 |

Random buy days in the same uptrends, 200 tries: average 0.142% a trade, best 0.333%; the rule 0.439%
Twelve months ahead (100% a position), resampled test months: 1 in 10 below -7.5%, middle 14.1%, 1 in 10 above 37.0%, losing year 20%
Data end: {'NSXUSD': '2026-11-13', 'SPXUSD': '2026-11-13'}
