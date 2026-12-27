# MORE DIPS

Round 15, re-registered 2026-12-27 before its results. The user asked for US100, US30 and gold (forex is tested beside it, spot15.json). The first version (SPY, QQQ, DIA, IWM) was cancelled and its output was not read. 10 dip rules x 4 market sets = 40 trials, on daily QQQ, DIA and GLD bars standing in for US100, US30 and gold. Dev up to 2018 (GLD from 2004): t >= 2.5 (weekly sums), 60% wins, positive average; of those, the one that buys in the most weeks. Test 2019 onward read once: t >= 1.65, 60% wins, positive. 2026 reported, never used to choose. Costs 0.06% a round trip plus 6% a year overnight fee. The test years were seen under related dip rules on US indices, so they are not fresh for the idea. Cumulative trials 433 with the forex round. [Experimental]

| Rule | Markets | Dev summary | Weeks with a buy % |
|---|---|---|---|
| down3_or_weak_ma5 | us100 | {'trades': 422, 'win_pct': 70.9, 'avg_trade_pct': 0.258, 'avg_win_pct': 1.11, 'avg_loss_pct': -1.81, 'worst_pct': -12.7, 't': 2.73} | 28.0 |
| down3_or_weak_ma5 | us100_us30 | {'trades': 895, 'win_pct': 66.9, 'avg_trade_pct': 0.098, 'avg_win_pct': 0.88, 'avg_loss_pct': -1.48, 'worst_pct': -12.7, 't': 1.46} | 41.0 |
| down3_or_weak_ma5 | us100_gold | {'trades': 687, 'win_pct': 68.7, 'avg_trade_pct': 0.163, 'avg_win_pct': 1.06, 'avg_loss_pct': -1.8, 'worst_pct': -14.4, 't': 2.11} | 38.0 |
| down3_or_weak_ma5 | us100_us30_gold | {'trades': 1160, 'win_pct': 66.6, 'avg_trade_pct': 0.078, 'avg_win_pct': 0.9, 'avg_loss_pct': -1.55, 'worst_pct': -14.4, 't': 1.31} | 49.0 |
| plus_rsi_ma5 | us100 | {'trades': 426, 'win_pct': 69.7, 'avg_trade_pct': 0.232, 'avg_win_pct': 1.11, 'avg_loss_pct': -1.79, 'worst_pct': -12.7, 't': 2.45} | 28.0 |
| plus_rsi_ma5 | us100_us30 | {'trades': 904, 'win_pct': 66.4, 'avg_trade_pct': 0.082, 'avg_win_pct': 0.87, 'avg_loss_pct': -1.48, 'worst_pct': -12.7, 't': 1.22} | 41.0 |
| plus_rsi_ma5 | us100_gold | {'trades': 698, 'win_pct': 68.1, 'avg_trade_pct': 0.155, 'avg_win_pct': 1.06, 'avg_loss_pct': -1.77, 'worst_pct': -14.4, 't': 2.04} | 38.0 |
| plus_rsi_ma5 | us100_us30_gold | {'trades': 1176, 'win_pct': 66.2, 'avg_trade_pct': 0.071, 'avg_win_pct': 0.9, 'avg_loss_pct': -1.54, 'worst_pct': -14.4, 't': 1.2} | 49.0 |
| plus_monday_ma5 | us100 | {'trades': 503, 'win_pct': 70.2, 'avg_trade_pct': 0.225, 'avg_win_pct': 1.02, 'avg_loss_pct': -1.66, 'worst_pct': -12.7, 't': 2.7} | 31.0 |
| plus_monday_ma5 | us100_us30 | {'trades': 1077, 'win_pct': 65.8, 'avg_trade_pct': 0.074, 'avg_win_pct': 0.83, 'avg_loss_pct': -1.38, 'worst_pct': -14.4, 't': 1.22} | 45.0 |
| plus_monday_ma5 | us100_gold | {'trades': 826, 'win_pct': 68.3, 'avg_trade_pct': 0.151, 'avg_win_pct': 1.02, 'avg_loss_pct': -1.71, 'worst_pct': -14.4, 't': 2.22} | 43.0 |
| plus_monday_ma5 | us100_us30_gold | {'trades': 1400, 'win_pct': 65.7, 'avg_trade_pct': 0.065, 'avg_win_pct': 0.87, 'avg_loss_pct': -1.48, 'worst_pct': -14.4, 't': 1.22} | 54.0 |
| down3_or_weak_high | us100 | {'trades': 369, 'win_pct': 70.2, 'avg_trade_pct': 0.254, 'avg_win_pct': 1.31, 'avg_loss_pct': -2.23, 'worst_pct': -12.7, 't': 2.21} | 26.0 |
| down3_or_weak_high | us100_us30 | {'trades': 769, 'win_pct': 65.5, 'avg_trade_pct': 0.095, 'avg_win_pct': 1.09, 'avg_loss_pct': -1.81, 'worst_pct': -12.7, 't': 1.15} | 38.0 |
| down3_or_weak_high | us100_gold | {'trades': 619, 'win_pct': 67.0, 'avg_trade_pct': 0.187, 'avg_win_pct': 1.3, 'avg_loss_pct': -2.07, 'worst_pct': -12.7, 't': 2.1} | 37.0 |
| down3_or_weak_high | us100_us30_gold | {'trades': 1019, 'win_pct': 64.8, 'avg_trade_pct': 0.093, 'avg_win_pct': 1.14, 'avg_loss_pct': -1.83, 'worst_pct': -12.7, 't': 1.31} | 46.0 |
| plus_rsi_high | us100 | {'trades': 375, 'win_pct': 69.3, 'avg_trade_pct': 0.233, 'avg_win_pct': 1.3, 'avg_loss_pct': -2.18, 'worst_pct': -12.7, 't': 2.06} | 26.0 |
| plus_rsi_high | us100_us30 | {'trades': 778, 'win_pct': 65.2, 'avg_trade_pct': 0.081, 'avg_win_pct': 1.08, 'avg_loss_pct': -1.8, 'worst_pct': -12.7, 't': 1.0} | 38.0 |
| plus_rsi_high | us100_gold | {'trades': 632, 'win_pct': 66.5, 'avg_trade_pct': 0.172, 'avg_win_pct': 1.29, 'avg_loss_pct': -2.04, 'worst_pct': -12.7, 't': 1.96} | 37.0 |
| plus_rsi_high | us100_us30_gold | {'trades': 1035, 'win_pct': 64.4, 'avg_trade_pct': 0.081, 'avg_win_pct': 1.13, 'avg_loss_pct': -1.82, 'worst_pct': -12.7, 't': 1.16} | 46.0 |
| plus_monday_high | us100 | {'trades': 423, 'win_pct': 68.3, 'avg_trade_pct': 0.163, 'avg_win_pct': 1.26, 'avg_loss_pct': -2.21, 'worst_pct': -15.2, 't': 1.45} | 28.0 |
| plus_monday_high | us100_us30 | {'trades': 892, 'win_pct': 65.1, 'avg_trade_pct': 0.03, 'avg_win_pct': 1.03, 'avg_loss_pct': -1.84, 'worst_pct': -15.2, 't': 0.38} | 42.0 |
| plus_monday_high | us100_gold | {'trades': 721, 'win_pct': 65.7, 'avg_trade_pct': 0.128, 'avg_win_pct': 1.28, 'avg_loss_pct': -2.08, 'worst_pct': -15.2, 't': 1.53} | 40.0 |
| plus_monday_high | us100_us30_gold | {'trades': 1190, 'win_pct': 64.4, 'avg_trade_pct': 0.042, 'avg_win_pct': 1.09, 'avg_loss_pct': -1.86, 'worst_pct': -15.2, 't': 0.62} | 51.0 |
| down3_or_weak_high_notrend | us100 | {'trades': 543, 'win_pct': 69.2, 'avg_trade_pct': 0.285, 'avg_win_pct': 1.71, 'avg_loss_pct': -2.93, 'worst_pct': -20.4, 't': 2.17} | 38.0 |
| down3_or_weak_high_notrend | us100_us30 | {'trades': 1123, 'win_pct': 66.6, 'avg_trade_pct': 0.216, 'avg_win_pct': 1.48, 'avg_loss_pct': -2.31, 'worst_pct': -20.4, 't': 2.32} | 52.0 |
| down3_or_weak_high_notrend | us100_gold | {'trades': 947, 'win_pct': 66.1, 'avg_trade_pct': 0.156, 'avg_win_pct': 1.54, 'avg_loss_pct': -2.55, 'worst_pct': -20.4, 't': 1.7} | 52.0 |
| down3_or_weak_high_notrend | us100_us30_gold | {'trades': 1527, 'win_pct': 65.4, 'avg_trade_pct': 0.154, 'avg_win_pct': 1.43, 'avg_loss_pct': -2.26, 'worst_pct': -20.4, 't': 2.03} | 61.0 |
| plus_rsi_ma5_notrend | us100 | {'trades': 626, 'win_pct': 69.0, 'avg_trade_pct': 0.243, 'avg_win_pct': 1.44, 'avg_loss_pct': -2.42, 'worst_pct': -20.4, 't': 2.24} | 41.0 |
| plus_rsi_ma5_notrend | us100_us30 | {'trades': 1288, 'win_pct': 67.2, 'avg_trade_pct': 0.145, 'avg_win_pct': 1.18, 'avg_loss_pct': -1.98, 'worst_pct': -20.4, 't': 1.9} | 54.0 |
| plus_rsi_ma5_notrend | us100_gold | {'trades': 1068, 'win_pct': 66.3, 'avg_trade_pct': 0.107, 'avg_win_pct': 1.26, 'avg_loss_pct': -2.16, 'worst_pct': -20.4, 't': 1.38} | 54.0 |
| plus_rsi_ma5_notrend | us100_us30_gold | {'trades': 1730, 'win_pct': 66.0, 'avg_trade_pct': 0.086, 'avg_win_pct': 1.13, 'avg_loss_pct': -1.94, 'worst_pct': -20.4, 't': 1.36} | 63.0 |
| two_of_four_ma5 | us100 | {'trades': 308, 'win_pct': 69.2, 'avg_trade_pct': 0.235, 'avg_win_pct': 1.28, 'avg_loss_pct': -2.12, 'worst_pct': -12.7, 't': 1.86} | 22.0 |
| two_of_four_ma5 | us100_us30 | {'trades': 642, 'win_pct': 67.3, 'avg_trade_pct': 0.098, 'avg_win_pct': 1.02, 'avg_loss_pct': -1.8, 'worst_pct': -12.7, 't': 1.1} | 32.0 |
| two_of_four_ma5 | us100_gold | {'trades': 488, 'win_pct': 67.6, 'avg_trade_pct': 0.163, 'avg_win_pct': 1.27, 'avg_loss_pct': -2.16, 'worst_pct': -12.7, 't': 1.6} | 30.0 |
| two_of_four_ma5 | us100_us30_gold | {'trades': 822, 'win_pct': 66.8, 'avg_trade_pct': 0.085, 'avg_win_pct': 1.07, 'avg_loss_pct': -1.89, 'worst_pct': -12.7, 't': 1.08} | 39.0 |
| two_of_four_ma5_notrend | us100 | {'trades': 466, 'win_pct': 68.9, 'avg_trade_pct': 0.284, 'avg_win_pct': 1.65, 'avg_loss_pct': -2.74, 'worst_pct': -20.3, 't': 2.06} | 33.0 |
| two_of_four_ma5_notrend | us100_us30 | {'trades': 942, 'win_pct': 67.9, 'avg_trade_pct': 0.194, 'avg_win_pct': 1.39, 'avg_loss_pct': -2.34, 'worst_pct': -20.3, 't': 1.95} | 44.0 |
| two_of_four_ma5_notrend | us100_gold | {'trades': 764, 'win_pct': 66.6, 'avg_trade_pct': 0.142, 'avg_win_pct': 1.49, 'avg_loss_pct': -2.55, 'worst_pct': -20.3, 't': 1.4} | 44.0 |
| two_of_four_ma5_notrend | us100_us30_gold | {'trades': 1240, 'win_pct': 66.8, 'avg_trade_pct': 0.128, 'avg_win_pct': 1.35, 'avg_loss_pct': -2.33, 'worst_pct': -20.3, 't': 1.53} | 53.0 |

Chosen on dev: {'name': 'plus_monday_ma5', 'signs': ['down3', 'weak', 'monday'], 'need': 1, 'exit': 'ma5', 'trend': True} on ['QQQ']

| Set | Fill | Period | Summary | Weeks with a buy % |
|---|---|---|---|---|
| us100 | close | dev | {'trades': 503, 'win_pct': 70.2, 'avg_trade_pct': 0.225, 'avg_win_pct': 1.02, 'avg_loss_pct': -1.66, 'worst_pct': -12.7, 't': 2.7} | 31.0 |
| us100 | close | test | {'trades': 233, 'win_pct': 69.1, 'avg_trade_pct': 0.341, 'avg_win_pct': 1.08, 'avg_loss_pct': -1.3, 'worst_pct': -7.4, 't': 3.34} | 47.0 |
| us100 | close | y2026 | {'trades': 29, 'win_pct': 58.6, 'avg_trade_pct': 0.281, 'avg_win_pct': 1.17, 'avg_loss_pct': -0.98, 'worst_pct': -3.0, 't': 1.07} | 50.0 |
| us100 | open | dev | {'trades': 503, 'win_pct': 66.0, 'avg_trade_pct': 0.205, 'avg_win_pct': 1.12, 'avg_loss_pct': -1.56, 'worst_pct': -11.5, 't': 2.43} | 31.0 |
| us100 | open | test | {'trades': 233, 'win_pct': 66.5, 'avg_trade_pct': 0.373, 'avg_win_pct': 1.19, 'avg_loss_pct': -1.25, 'worst_pct': -6.7, 't': 3.6} | 48.0 |
| us100 | open | y2026 | {'trades': 29, 'win_pct': 62.1, 'avg_trade_pct': 0.256, 'avg_win_pct': 1.04, 'avg_loss_pct': -1.02, 'worst_pct': -3.7, 't': 1.01} | 50.0 |
| QQQ | close | dev | {'trades': 503, 'win_pct': 70.2, 'avg_trade_pct': 0.225, 'avg_win_pct': 1.02, 'avg_loss_pct': -1.66, 'worst_pct': -12.7, 't': 2.7} | 31.0 |
| QQQ | close | test | {'trades': 233, 'win_pct': 69.1, 'avg_trade_pct': 0.341, 'avg_win_pct': 1.08, 'avg_loss_pct': -1.3, 'worst_pct': -7.4, 't': 3.34} | 47.0 |
| QQQ | close | y2026 | {'trades': 29, 'win_pct': 58.6, 'avg_trade_pct': 0.281, 'avg_win_pct': 1.17, 'avg_loss_pct': -0.98, 'worst_pct': -3.0, 't': 1.07} | 50.0 |
| QQQ | open | dev | {'trades': 503, 'win_pct': 66.0, 'avg_trade_pct': 0.205, 'avg_win_pct': 1.12, 'avg_loss_pct': -1.56, 'worst_pct': -11.5, 't': 2.43} | 31.0 |
| QQQ | open | test | {'trades': 233, 'win_pct': 66.5, 'avg_trade_pct': 0.373, 'avg_win_pct': 1.19, 'avg_loss_pct': -1.25, 'worst_pct': -6.7, 't': 3.6} | 48.0 |
| QQQ | open | y2026 | {'trades': 29, 'win_pct': 62.1, 'avg_trade_pct': 0.256, 'avg_win_pct': 1.04, 'avg_loss_pct': -1.02, 'worst_pct': -3.7, 't': 1.01} | 50.0 |

Passed the test: True. Ahead in 2026: True

| Period | Account, equal slice each | Holding them all in equal parts |
|---|---|---|
| dev | {'per_year_pct': 5.0, 'max_drawdown_pct': -21.3, 'sharpe': 0.46} | {'per_year_pct': 6.1, 'max_drawdown_pct': -83.0, 'sharpe': 0.35} |
| test | {'per_year_pct': 9.7, 'max_drawdown_pct': -17.3, 'sharpe': 0.86} | {'per_year_pct': 21.2, 'max_drawdown_pct': -35.1, 'sharpe': 0.91} |
| y2026 | {'per_year_pct': 8.4, 'max_drawdown_pct': -7.3, 'sharpe': 0.66} | {'per_year_pct': 11.9, 'max_drawdown_pct': -19.9, 'sharpe': 0.58} |

| Year | Account % | Trades sold | Wins |
|---|---|---|---|
| 1999 | 2.80 | 2 | 1 |
| 2000 | 15.14 | 30 | 21 |
| 2001 | -6.46 | 2 | 0 |
| 2002 | 4.05 | 3 | 2 |
| 2003 | 31.93 | 32 | 27 |
| 2004 | 13.95 | 32 | 22 |
| 2005 | -8.73 | 25 | 12 |
| 2006 | 0.27 | 23 | 16 |
| 2007 | 5.05 | 37 | 30 |
| 2008 | -6.65 | 8 | 4 |
| 2009 | 6.22 | 24 | 17 |
| 2010 | 4.79 | 31 | 20 |
| 2011 | -7.76 | 29 | 18 |
| 2012 | -0.29 | 29 | 19 |
| 2013 | 14.23 | 36 | 30 |
| 2014 | 15.71 | 36 | 29 |
| 2015 | 1.41 | 38 | 20 |
| 2016 | -0.05 | 23 | 17 |
| 2017 | 16.07 | 31 | 23 |
| 2018 | 6.99 | 32 | 25 |
| 2019 | -2.91 | 28 | 20 |
| 2020 | 41.97 | 34 | 30 |
| 2021 | 13.78 | 37 | 24 |
| 2022 | -6.05 | 3 | 2 |
| 2023 | 15.29 | 36 | 24 |
| 2024 | 6.91 | 39 | 24 |
| 2025 | 7.01 | 26 | 20 |
| 2026 | 7.96 | 30 | 17 |

| Month | Account % | Trades sold | Wins |
|---|---|---|---|
| 2026-01 | 0.04 | 2 | 0 |
| 2026-02 | 4.74 | 4 | 4 |
| 2026-03 | 0.82 | 3 | 2 |
| 2026-04 | -0.46 | 1 | 0 |
| 2026-05 | 2.16 | 2 | 2 |
| 2026-06 | 0.67 | 3 | 2 |
| 2026-07 | 2.04 | 4 | 2 |
| 2026-08 | -1.89 | 5 | 2 |
| 2026-09 | 1.41 | 1 | 1 |
| 2026-10 | -0.96 | 4 | 2 |
| 2026-11 | -0.72 | 1 | 0 |
| 2026-12 | 0.00 | 0 | 0 |

| Week | Account % | Trades sold | Wins |
|---|---|---|---|
| 2026-12-07/2026-12-13 | 0.00 | 0 | 0 |
| 2026-12-14/2026-12-20 | 0.00 | 0 | 0 |
| 2026-12-21/2026-12-27 | 0.00 | 0 | 0 |

Random buy days (same trend filter, exits and rate), 200 tries: average 0.084% a trade, best 0.289%, wins 61%; the rule 0.341%
Twelve months ahead, resampled test months: 1 in 10 below -2.1%, middle 9.8%, 1 in 10 above 23.1%, losing year 15%
QQQ: last bar 2026-12-24, buy sign on it False, open []

| ETF | Bought | Sold | Result % |
|---|---|---|---|

END OF ROUND
