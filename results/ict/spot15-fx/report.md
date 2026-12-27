# SPOT DIPS

Round 15b, pre-registered 2026-12-27 before its results. The same 10 dip rules on nine forex pairs (bought and mirrored short, pooled) and on gold (buy only), one-minute data, decided at 15:50 New York. 20 trials. Dev 2011-2018: t >= 2, 60% wins, positive average, most markets ahead; of those the busiest. Then 2019 onward: t >= 1.65. Forex cost: FXCM median spread, half of it again as slippage, commission, 2% a year overnight. Gold: assumed 0.35 USD spread and 6% a year (set as finance_long for gold through its own run). Gold and forex dips failed in earlier rounds under other rules. Cumulative trials 433. [Experimental]

| Rule | Set | Dev summary | Before costs, average % | Weeks with a trade % | Markets ahead |
|---|---|---|---|---|---|
| down3_or_weak_ma5 | forex | {'trades': 2368, 'win_pct': 63.0, 'avg_trade_pct': -0.045, 'avg_win_pct': 0.45, 'avg_loss_pct': -0.88, 'worst_pct': -5.5, 't': -1.91} | -0.005 | 99.0 | 6/18 |
| plus_rsi_ma5 | forex | {'trades': 2392, 'win_pct': 62.7, 'avg_trade_pct': -0.046, 'avg_win_pct': 0.45, 'avg_loss_pct': -0.88, 'worst_pct': -5.5, 't': -1.95} | -0.006 | 99.0 | 5/18 |
| plus_monday_ma5 | forex | {'trades': 2856, 'win_pct': 62.9, 'avg_trade_pct': -0.047, 'avg_win_pct': 0.42, 'avg_loss_pct': -0.84, 'worst_pct': -5.8, 't': -2.24} | -0.009 | 100.0 | 4/18 |
| down3_or_weak_high | forex | {'trades': 2032, 'win_pct': 60.9, 'avg_trade_pct': -0.048, 'avg_win_pct': 0.62, 'avg_loss_pct': -1.08, 'worst_pct': -5.3, 't': -1.63} | 0.002 | 99.0 | 5/18 |
| plus_rsi_high | forex | {'trades': 2051, 'win_pct': 60.7, 'avg_trade_pct': -0.05, 'avg_win_pct': 0.61, 'avg_loss_pct': -1.08, 'worst_pct': -5.3, 't': -1.67} | 0.001 | 99.0 | 6/18 |
| plus_monday_high | forex | {'trades': 2366, 'win_pct': 61.0, 'avg_trade_pct': -0.058, 'avg_win_pct': 0.59, 'avg_loss_pct': -1.08, 'worst_pct': -5.8, 't': -2.05} | -0.009 | 100.0 | 5/18 |
| down3_or_weak_high_notrend | forex | {'trades': 4109, 'win_pct': 60.2, 'avg_trade_pct': -0.039, 'avg_win_pct': 0.64, 'avg_loss_pct': -1.06, 'worst_pct': -17.6, 't': -1.78} | 0.012 | 100.0 | 3/18 |
| plus_rsi_ma5_notrend | forex | {'trades': 4871, 'win_pct': 62.7, 'avg_trade_pct': -0.024, 'avg_win_pct': 0.48, 'avg_loss_pct': -0.88, 'worst_pct': -17.6, 't': -1.31} | 0.017 | 100.0 | 5/18 |
| two_of_four_ma5 | forex | {'trades': 1776, 'win_pct': 63.0, 'avg_trade_pct': -0.036, 'avg_win_pct': 0.52, 'avg_loss_pct': -0.97, 'worst_pct': -5.5, 't': -1.17} | 0.008 | 98.0 | 5/18 |
| two_of_four_ma5_notrend | forex | {'trades': 3721, 'win_pct': 62.1, 'avg_trade_pct': -0.031, 'avg_win_pct': 0.54, 'avg_loss_pct': -0.96, 'worst_pct': -17.6, 't': -1.34} | 0.014 | 100.0 | 5/18 |

Qualified on dev: []

END OF ROUND
