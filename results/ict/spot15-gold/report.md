# SPOT DIPS

Round 15b, pre-registered 2026-12-27 before its results. The same 10 dip rules on nine forex pairs (bought and mirrored short, pooled) and on gold (buy only), one-minute data, decided at 15:50 New York. 20 trials. Dev 2011-2018: t >= 2, 60% wins, positive average, most markets ahead; of those the busiest. Then 2019 onward: t >= 1.65. Forex cost: FXCM median spread, half of it again as slippage, commission, 2% a year overnight. Gold: assumed 0.35 USD spread and 6% a year (set as finance_long for gold through its own run). Gold and forex dips failed in earlier rounds under other rules. Cumulative trials 433. [Experimental]

| Rule | Set | Dev summary | Before costs, average % | Weeks with a trade % | Markets ahead |
|---|---|---|---|---|---|
| down3_or_weak_ma5 | gold | {'trades': 108, 'win_pct': 63.9, 'avg_trade_pct': -0.194, 'avg_win_pct': 0.78, 'avg_loss_pct': -1.92, 'worst_pct': -7.6, 't': -1.13} | -0.078 | 23.0 | 0/1 |
| plus_rsi_ma5 | gold | {'trades': 111, 'win_pct': 63.1, 'avg_trade_pct': -0.184, 'avg_win_pct': 0.79, 'avg_loss_pct': -1.85, 'worst_pct': -7.6, 't': -1.1} | -0.067 | 24.0 | 0/1 |
| plus_monday_ma5 | gold | {'trades': 128, 'win_pct': 64.8, 'avg_trade_pct': -0.152, 'avg_win_pct': 0.76, 'avg_loss_pct': -1.83, 'worst_pct': -7.6, 't': -0.98} | -0.042 | 27.0 | 0/1 |
| down3_or_weak_high | gold | {'trades': 97, 'win_pct': 62.9, 'avg_trade_pct': -0.087, 'avg_win_pct': 1.05, 'avg_loss_pct': -2.01, 'worst_pct': -7.4, 't': -0.45} | 0.052 | 22.0 | 0/1 |
| plus_rsi_high | gold | {'trades': 99, 'win_pct': 60.6, 'avg_trade_pct': -0.1, 'avg_win_pct': 1.06, 'avg_loss_pct': -1.88, 'worst_pct': -7.4, 't': -0.53} | 0.040 | 23.0 | 0/1 |
| plus_monday_high | gold | {'trades': 112, 'win_pct': 64.3, 'avg_trade_pct': -0.125, 'avg_win_pct': 1.05, 'avg_loss_pct': -2.23, 'worst_pct': -10.4, 't': -0.63} | 0.012 | 25.0 | 0/1 |
| down3_or_weak_high_notrend | gold | {'trades': 214, 'win_pct': 58.4, 'avg_trade_pct': -0.228, 'avg_win_pct': 1.03, 'avg_loss_pct': -1.99, 'worst_pct': -8.5, 't': -1.63} | -0.082 | 49.0 | 0/1 |
| plus_rsi_ma5_notrend | gold | {'trades': 244, 'win_pct': 57.8, 'avg_trade_pct': -0.231, 'avg_win_pct': 0.86, 'avg_loss_pct': -1.72, 'worst_pct': -10.3, 't': -1.86} | -0.112 | 53.0 | 0/1 |
| two_of_four_ma5 | gold | {'trades': 81, 'win_pct': 54.3, 'avg_trade_pct': -0.343, 'avg_win_pct': 1.09, 'avg_loss_pct': -2.04, 'worst_pct': -5.9, 't': -1.46} | -0.203 | 19.0 | 0/1 |
| two_of_four_ma5_notrend | gold | {'trades': 179, 'win_pct': 55.3, 'avg_trade_pct': -0.318, 'avg_win_pct': 1.08, 'avg_loss_pct': -2.05, 'worst_pct': -8.7, 't': -1.96} | -0.182 | 41.0 | 0/1 |

Qualified on dev: []

END OF ROUND
