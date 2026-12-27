# MOMENTUM

Round 20, pre-registered 2026-12-27 before its results. The user wants 50 to 60% wins, a trade every week and +10% in 2026. Same noise-band entry, first break of the day only, with exits that win more often. 9 settings on US100 (US500 is a cross-check). 2011-2018 at 0.01% a round trip: t >= 2, 52% wins, positive. If several qualify, the one with most weeks, then the higher t. Then 2019 onward at the real point cost: t >= 1.65, 50% wins. The entry's 2019-2026 results with other exits were seen in round 18. Cumulative trials 506. [Experimental]

| Rule | Set | Dev summary | Before costs, average % | Weeks with a trade % | Markets ahead |
|---|---|---|---|---|---|
| both_close | us100 | {'trades': 1079, 'win_pct': 50.7, 'avg_trade_pct': 0.02, 'avg_win_pct': 0.53, 'avg_loss_pct': -0.5, 'worst_pct': -5.6, 't': 0.89} | 0.030 | 90.0 | 1/1 |
| both_t0.5_s0.5 | us100 | {'trades': 1079, 'win_pct': 52.0, 'avg_trade_pct': 0.016, 'avg_win_pct': 0.43, 'avg_loss_pct': -0.43, 'worst_pct': -1.7, 't': 1.05} | 0.026 | 90.0 | 1/1 |
| both_t0.3_s0.6 | us100 | {'trades': 1079, 'win_pct': 62.0, 'avg_trade_pct': 0.006, 'avg_win_pct': 0.3, 'avg_loss_pct': -0.48, 'worst_pct': -2.0, 't': 0.47} | 0.016 | 90.0 | 1/1 |
| long_close | us100 | {'trades': 584, 'win_pct': 54.6, 'avg_trade_pct': 0.03, 'avg_win_pct': 0.43, 'avg_loss_pct': -0.45, 'worst_pct': -4.0, 't': 1.21} | 0.040 | 78.0 | 1/1 |
| long_t0.5_s0.5 | us100 | {'trades': 584, 'win_pct': 53.6, 'avg_trade_pct': 0.019, 'avg_win_pct': 0.37, 'avg_loss_pct': -0.39, 'worst_pct': -1.5, 't': 1.1} | 0.029 | 78.0 | 1/1 |
| long_t0.3_s0.6 | us100 | {'trades': 584, 'win_pct': 61.6, 'avg_trade_pct': 0.016, 'avg_win_pct': 0.28, 'avg_loss_pct': -0.41, 'worst_pct': -1.7, 't': 0.98} | 0.026 | 78.0 | 1/1 |
| trend_close | us100 | {'trades': 575, 'win_pct': 52.2, 'avg_trade_pct': 0.0, 'avg_win_pct': 0.44, 'avg_loss_pct': -0.48, 'worst_pct': -5.6, 't': 0.0} | 0.010 | 76.0 | 1/1 |
| trend_t0.5_s0.5 | us100 | {'trades': 575, 'win_pct': 52.9, 'avg_trade_pct': 0.021, 'avg_win_pct': 0.39, 'avg_loss_pct': -0.4, 'worst_pct': -1.7, 't': 1.1} | 0.031 | 76.0 | 1/1 |
| trend_t0.3_s0.6 | us100 | {'trades': 575, 'win_pct': 60.9, 'avg_trade_pct': 0.008, 'avg_win_pct': 0.29, 'avg_loss_pct': -0.43, 'worst_pct': -2.0, 't': 0.45} | 0.018 | 76.0 | 1/1 |
| both_close | us500_check | {'trades': 609, 'win_pct': 49.8, 'avg_trade_pct': 0.001, 'avg_win_pct': 0.49, 'avg_loss_pct': -0.48, 'worst_pct': -4.5, 't': 0.04} | 0.011 | 58.0 | 1/1 |
| both_t0.5_s0.5 | us500_check | {'trades': 609, 'win_pct': 50.4, 'avg_trade_pct': -0.01, 'avg_win_pct': 0.38, 'avg_loss_pct': -0.41, 'worst_pct': -1.5, 't': -0.59} | 0.000 | 58.0 | 0/1 |
| both_t0.3_s0.6 | us500_check | {'trades': 609, 'win_pct': 60.9, 'avg_trade_pct': -0.01, 'avg_win_pct': 0.27, 'avg_loss_pct': -0.45, 'worst_pct': -1.8, 't': -0.67} | 0.000 | 58.0 | 0/1 |
| long_close | us500_check | {'trades': 314, 'win_pct': 51.0, 'avg_trade_pct': -0.024, 'avg_win_pct': 0.38, 'avg_loss_pct': -0.45, 'worst_pct': -3.1, 't': -0.76} | -0.014 | 44.0 | 0/1 |
| long_t0.5_s0.5 | us500_check | {'trades': 314, 'win_pct': 49.7, 'avg_trade_pct': -0.025, 'avg_win_pct': 0.34, 'avg_loss_pct': -0.38, 'worst_pct': -1.2, 't': -1.09} | -0.015 | 44.0 | 0/1 |
| long_t0.3_s0.6 | us500_check | {'trades': 314, 'win_pct': 56.4, 'avg_trade_pct': -0.043, 'avg_win_pct': 0.26, 'avg_loss_pct': -0.43, 'worst_pct': -1.4, 't': -2.07} | -0.033 | 44.0 | 0/1 |
| trend_close | us500_check | {'trades': 314, 'win_pct': 50.0, 'avg_trade_pct': -0.054, 'avg_win_pct': 0.4, 'avg_loss_pct': -0.51, 'worst_pct': -4.5, 't': -1.42} | -0.044 | 45.0 | 0/1 |
| trend_t0.5_s0.5 | us500_check | {'trades': 314, 'win_pct': 50.3, 'avg_trade_pct': -0.012, 'avg_win_pct': 0.37, 'avg_loss_pct': -0.4, 'worst_pct': -1.5, 't': -0.41} | -0.002 | 45.0 | 0/1 |
| trend_t0.3_s0.6 | us500_check | {'trades': 314, 'win_pct': 58.6, 'avg_trade_pct': -0.016, 'avg_win_pct': 0.28, 'avg_loss_pct': -0.43, 'worst_pct': -1.8, 't': -0.66} | -0.006 | 45.0 | 0/1 |

Qualified on dev: []

END OF ROUND
