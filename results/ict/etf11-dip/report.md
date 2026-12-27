# ROUND TEN: buy-only ETF dip rule, improved on 1999-2012

Round 11, pre-registered 2026-12-27 before its results. Round 10 missed its bar on 1999-2012 (t 1.57 and 1.70 against 2.0), so 2013-2026 is unread for this strategy. 14 variants on 1999-2012 only: buy at the next open or with a one-day limit order 0.5 ATR under the signal close (filled only if price trades through it; one order per free slot); stop 3 ATR or none; sell after a close above the previous high or above the 5-day average; RSI(2) under 10 or 25. The bar is raised to t >= 2.5 and 60% wins; of those that clear it, the one with the most active weeks is kept. Then 2013 to 2026-12-24 is read once; it passes with t >= 1.65, 60% wins and a profit in 2025-2026. Everything else as round 10. SPY, QQQ, DIA and IWM were seen in earlier rounds in all years under a similar rule. Cumulative trials 348. [Experimental]

| Variant | Trades checked in both engines | Dev summary | Weeks with a buy % |
|---|---|---|---|
| rsi10_open_stop_ma5 | 2887 | {'trades': 922, 'win_pct': 67.4, 'avg_trade_pct': 0.221, 'avg_win_pct': 1.32, 'avg_loss_pct': -2.04, 'worst_pct': -14.9, 't': 1.96} | 47.0 |
| rsi10_open_nostop_high | 2721 | {'trades': 864, 'win_pct': 68.6, 'avg_trade_pct': 0.28, 'avg_win_pct': 1.31, 'avg_loss_pct': -1.97, 'worst_pct': -16.9, 't': 2.17} | 46.0 |
| rsi10_open_nostop_ma5 | 2757 | {'trades': 876, 'win_pct': 68.5, 'avg_trade_pct': 0.297, 'avg_win_pct': 1.3, 'avg_loss_pct': -1.89, 'worst_pct': -16.9, 't': 2.3} | 46.0 |
| rsi10_limit_stop_high | 1400 | {'trades': 481, 'win_pct': 68.8, 'avg_trade_pct': 0.322, 'avg_win_pct': 1.62, 'avg_loss_pct': -2.54, 'worst_pct': -14.9, 't': 1.85} | 30.0 |
| rsi10_limit_stop_ma5 | 1410 | {'trades': 488, 'win_pct': 69.9, 'avg_trade_pct': 0.389, 'avg_win_pct': 1.59, 'avg_loss_pct': -2.39, 'worst_pct': -14.9, 't': 2.23} | 30.0 |
| rsi10_limit_nostop_high | 1363 | {'trades': 461, 'win_pct': 69.0, 'avg_trade_pct': 0.47, 'avg_win_pct': 1.63, 'avg_loss_pct': -2.1, 'worst_pct': -15.3, 't': 2.53} | 29.0 |
| rsi10_limit_nostop_ma5 | 1377 | {'trades': 467, 'win_pct': 70.0, 'avg_trade_pct': 0.495, 'avg_win_pct': 1.57, 'avg_loss_pct': -2.02, 'worst_pct': -15.3, 't': 2.67} | 29.0 |
| rsi25_open_stop_ma5 | 6112 | {'trades': 1834, 'win_pct': 63.5, 'avg_trade_pct': 0.137, 'avg_win_pct': 1.32, 'avg_loss_pct': -1.93, 'worst_pct': -14.9, 't': 1.77} | 72.0 |
| rsi25_open_nostop_high | 5627 | {'trades': 1654, 'win_pct': 64.6, 'avg_trade_pct': 0.212, 'avg_win_pct': 1.37, 'avg_loss_pct': -1.89, 'worst_pct': -17.8, 't': 2.43} | 70.0 |
| rsi25_open_nostop_ma5 | 5782 | {'trades': 1742, 'win_pct': 64.4, 'avg_trade_pct': 0.208, 'avg_win_pct': 1.28, 'avg_loss_pct': -1.73, 'worst_pct': -17.8, 't': 2.52} | 71.0 |
| rsi25_limit_stop_high | 3266 | {'trades': 997, 'win_pct': 66.6, 'avg_trade_pct': 0.22, 'avg_win_pct': 1.54, 'avg_loss_pct': -2.41, 'worst_pct': -14.9, 't': 1.91} | 52.0 |
| rsi25_limit_stop_ma5 | 3294 | {'trades': 1011, 'win_pct': 66.6, 'avg_trade_pct': 0.201, 'avg_win_pct': 1.46, 'avg_loss_pct': -2.31, 'worst_pct': -14.9, 't': 1.78} | 52.0 |
| rsi25_limit_nostop_high | 3142 | {'trades': 950, 'win_pct': 67.6, 'avg_trade_pct': 0.289, 'avg_win_pct': 1.48, 'avg_loss_pct': -2.19, 'worst_pct': -17.7, 't': 2.28} | 51.0 |
| rsi25_limit_nostop_ma5 | 3183 | {'trades': 964, 'win_pct': 66.8, 'avg_trade_pct': 0.26, 'avg_win_pct': 1.42, 'avg_loss_pct': -2.07, 'worst_pct': -17.7, 't': 2.07} | 51.0 |

Chosen on dev: rsi25_open_nostop_ma5

| Period | Trades | Weeks with a buy % | Weeks with a position or trade % | Account | SPY buy and hold | Time in market % |
|---|---|---|---|---|---|---|
| dev | {'trades': 1742, 'win_pct': 64.4, 'avg_trade_pct': 0.208, 'avg_win_pct': 1.28, 'avg_loss_pct': -1.73, 'worst_pct': -17.8, 't': 2.52} | 71.0 | 84 | {'per_year_pct': 4.9, 'max_drawdown_pct': -15.8, 'sharpe': 0.54} | {'per_year_pct': 2.8, 'max_drawdown_pct': -55.2, 'sharpe': 0.23} | 35 |
| test | {'trades': 2153, 'win_pct': 65.2, 'avg_trade_pct': 0.177, 'avg_win_pct': 1.09, 'avg_loss_pct': -1.54, 'worst_pct': -16.0, 't': 3.07} | 82.0 | 95 | {'per_year_pct': 5.3, 'max_drawdown_pct': -13.1, 'sharpe': 0.57} | {'per_year_pct': 14.2, 'max_drawdown_pct': -33.7, 'sharpe': 0.87} | 45 |
| recent | {'trades': 345, 'win_pct': 62.0, 'avg_trade_pct': 0.147, 'avg_win_pct': 1.24, 'avg_loss_pct': -1.64, 'worst_pct': -9.4, 't': 1.1} | 91.0 | 98 | {'per_year_pct': 5.0, 'max_drawdown_pct': -10.4, 'sharpe': 0.5} | {'per_year_pct': 14.0, 'max_drawdown_pct': -18.8, 'sharpe': 0.83} | 52 |
| all | {'trades': 4002, 'win_pct': 65.1, 'avg_trade_pct': 0.2, 'avg_win_pct': 1.17, 'avg_loss_pct': -1.61, 'worst_pct': -17.8, 't': 4.2} | 69.0 | 82 | {'per_year_pct': 4.6, 'max_drawdown_pct': -15.8, 'sharpe': 0.54} | {'per_year_pct': 10.4, 'max_drawdown_pct': -55.2, 'sharpe': 0.63} | 39 |

Passed the test: True

Index ETFs, all years: {'trades': 1252, 'win_pct': 64.1, 'avg_trade_pct': 0.188, 'avg_win_pct': 1.14, 'avg_loss_pct': -1.5, 'worst_pct': -17.8, 't': 3.05}
Sector ETFs (never used before), all years: {'trades': 2750, 'win_pct': 65.5, 'avg_trade_pct': 0.206, 'avg_win_pct': 1.19, 'avg_loss_pct': -1.67, 'worst_pct': -16.0, 't': 4.13}

| ETF | Trades | Win % | Avg trade % |
|---|---|---|---|
| DIA | 311 | 59 | 0.01 |
| IWM | 273 | 60 | -0.02 |
| QQQ | 304 | 69 | 0.42 |
| SPY | 364 | 68 | 0.30 |
| XLB | 299 | 61 | 0.05 |
| XLE | 305 | 64 | 0.34 |
| XLF | 286 | 66 | 0.36 |
| XLI | 298 | 67 | 0.16 |
| XLK | 270 | 65 | 0.16 |
| XLP | 350 | 64 | 0.13 |
| XLU | 315 | 66 | 0.10 |
| XLV | 321 | 69 | 0.27 |
| XLY | 306 | 67 | 0.29 |

| Year | Account % | SPY % | Trades sold | Win % |
|---|---|---|---|---|
| 1993 | -0.0 | nan | 4 | 75 |
| 1994 | -0.3 | -2.2 | 14 | 64 |
| 1995 | 3.3 | 37.3 | 22 | 91 |
| 1996 | -0.3 | 22.5 | 17 | 41 |
| 1997 | 3.4 | 33.5 | 21 | 71 |
| 1998 | 3.7 | 28.7 | 23 | 83 |
| 1999 | 4.0 | 20.4 | 60 | 60 |
| 2000 | 5.4 | -9.7 | 154 | 63 |
| 2001 | 6.6 | -11.8 | 106 | 59 |
| 2002 | -4.3 | -21.6 | 68 | 50 |
| 2003 | 15.4 | 28.2 | 126 | 72 |
| 2004 | 6.4 | 10.7 | 168 | 57 |
| 2005 | -0.4 | 4.3 | 159 | 58 |
| 2006 | 14.7 | 15.8 | 174 | 72 |
| 2007 | -0.4 | 5.1 | 156 | 69 |
| 2008 | -4.7 | -36.8 | 54 | 54 |
| 2009 | 21.4 | 26.3 | 99 | 75 |
| 2010 | 2.0 | 15.0 | 141 | 66 |
| 2011 | -1.1 | 1.9 | 128 | 68 |
| 2012 | 8.0 | 15.4 | 150 | 64 |
| 2013 | 10.7 | 32.3 | 150 | 67 |
| 2014 | 4.2 | 13.5 | 158 | 69 |
| 2015 | -1.0 | 1.2 | 137 | 61 |
| 2016 | 12.1 | 12.0 | 140 | 67 |
| 2017 | 12.7 | 21.7 | 189 | 68 |
| 2018 | -10.3 | -4.6 | 145 | 60 |
| 2019 | 15.7 | 31.2 | 161 | 75 |
| 2020 | 6.0 | 18.3 | 119 | 73 |
| 2021 | 14.5 | 28.7 | 194 | 66 |
| 2022 | 0.3 | -18.2 | 90 | 62 |
| 2023 | -0.4 | 26.2 | 151 | 62 |
| 2024 | 5.5 | 24.9 | 180 | 59 |
| 2025 | 10.4 | 17.7 | 154 | 68 |
| 2026 | -0.9 | 9.8 | 190 | 57 |

| Month | Account % | Trades sold | Wins |
|---|---|---|---|
| 2026-01 | 0.57 | 15 | 8 |
| 2026-02 | 2.79 | 22 | 16 |
| 2026-03 | -1.93 | 14 | 4 |
| 2026-04 | -0.40 | 12 | 9 |
| 2026-05 | -0.59 | 15 | 8 |
| 2026-06 | 2.13 | 19 | 12 |
| 2026-07 | 3.20 | 25 | 18 |
| 2026-08 | 1.56 | 15 | 9 |
| 2026-09 | -1.50 | 15 | 6 |
| 2026-10 | 0.97 | 16 | 11 |
| 2026-11 | -4.51 | 14 | 5 |
| 2026-12 | -2.84 | 8 | 3 |

Last week (2026-12-14 to 2026-12-18): account -0.30%

| ETF | Bought | Sold | Reason | Result % |
|---|---|---|---|---|
| XLY | 2026-12-07 | 2026-12-18 | target | -2.36 |
| XLF | 2026-12-07 | 2026-12-18 | target | -4.20 |
| DIA | 2026-12-07 | 2026-12-18 | target | -3.50 |
| XLB | 2026-12-09 | 2026-12-21 | target | -4.53 |
| XLP | 2026-12-10 | 2026-12-21 | target | -1.92 |

This week (2026-12-21 to 2026-12-24): account -0.09%

| ETF | Bought | Sold | Reason | Result % |
|---|---|---|---|---|
| XLB | 2026-12-09 | 2026-12-21 | target | -4.53 |
| XLP | 2026-12-10 | 2026-12-21 | target | -1.92 |

Open at the end: []
Buy at the next open: []

## Trying to break it (test period)

- As tested: {'trades': 2153, 'win_pct': 65.2, 'avg_trade_pct': 0.177, 'avg_win_pct': 1.09, 'avg_loss_pct': -1.54, 'worst_pct': -16.0, 't': 3.07}
- Costs twice as high: {'trades': 2153, 'win_pct': 63.4, 'avg_trade_pct': 0.117, 'avg_win_pct': 1.06, 'avg_loss_pct': -1.53, 'worst_pct': -16.1, 't': 2.03}, {'per_year_pct': 3.4, 'max_drawdown_pct': -14.5, 'sharpe': 0.38}
- Costs five times as high: {'trades': 2153, 'win_pct': 58.1, 'avg_trade_pct': -0.063, 'avg_win_pct': 0.97, 'avg_loss_pct': -1.5, 'worst_pct': -16.3, 't': -1.09}, {'per_year_pct': -2.2, 'max_drawdown_pct': -30.7, 'sharpe': -0.17}
- Every buy one day late: 3821 trades, win 62.7%, average 0.151%
- Random buy days in the same uptrends, same exits, 200 tries: average 0.068% a trade (best try 0.106%), win 59.0%; the rule: 0.228%, win 66.6%
- Twelve months ahead, resampled test months: bad case (1 in 10) -5.1%, middle 5.6%, good case (1 in 10) 16.5%, chance of a losing year 25%
- Months in profit in the test: 62% (flat or no trades 0%); worst month -7.2%
- Longest run of losing trades: 11

END OF ROUND
