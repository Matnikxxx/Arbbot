# MOMENTUM

Round 21, pre-registered 2026-12-27 before its results. Overnight holds with 50 to 60% wins in mind: 16 settings on US100 and gold (US500 is a cross-check) = 32 trials. 2011-2018 at 0.01% a round trip plus 6% a year overnight fee: t >= 2, 55% wins, positive. If several qualify on a market, the one with the highest t among those trading in at least 80% of weeks. Then 2019 onward at the real point cost: t >= 1.65, 53% wins. Round 7 tested plain overnight holding at a fixed point cost and it failed. Cumulative trials 538. [Experimental]

| Rule | Set | Dev summary | Before costs, average % | Weeks with a trade % | Markets ahead |
|---|---|---|---|---|---|
| any_up_open | us100 | {'trades': 1570, 'win_pct': 54.7, 'avg_trade_pct': 0.008, 'avg_win_pct': 0.36, 'avg_loss_pct': -0.41, 'worst_pct': -4.9, 't': 0.6} | 0.042 | 83.0 | 1/1 |
| any_up_close | us100 | {'trades': 1570, 'win_pct': 53.1, 'avg_trade_pct': 0.012, 'avg_win_pct': 0.65, 'avg_loss_pct': -0.71, 'worst_pct': -8.4, 't': 0.54} | 0.047 | 83.0 | 1/1 |
| any_open | us100 | {'trades': 1787, 'win_pct': 54.3, 'avg_trade_pct': 0.013, 'avg_win_pct': 0.4, 'avg_loss_pct': -0.45, 'worst_pct': -4.9, 't': 1.01} | 0.047 | 91.0 | 1/1 |
| any_close | us100 | {'trades': 1787, 'win_pct': 53.7, 'avg_trade_pct': 0.03, 'avg_win_pct': 0.72, 'avg_loss_pct': -0.77, 'worst_pct': -8.4, 't': 1.21} | 0.064 | 91.0 | 1/1 |
| down_up_open | us100 | {'trades': 679, 'win_pct': 58.8, 'avg_trade_pct': 0.026, 'avg_win_pct': 0.39, 'avg_loss_pct': -0.49, 'worst_pct': -4.9, 't': 1.12} | 0.060 | 74.0 | 1/1 |
| down_up_close | us100 | {'trades': 679, 'win_pct': 55.1, 'avg_trade_pct': 0.029, 'avg_win_pct': 0.71, 'avg_loss_pct': -0.81, 'worst_pct': -8.4, 't': 0.74} | 0.062 | 74.0 | 1/1 |
| down_open | us100 | {'trades': 795, 'win_pct': 58.0, 'avg_trade_pct': 0.029, 'avg_win_pct': 0.44, 'avg_loss_pct': -0.54, 'worst_pct': -4.9, 't': 1.27} | 0.063 | 84.0 | 1/1 |
| down_close | us100 | {'trades': 795, 'win_pct': 56.0, 'avg_trade_pct': 0.056, 'avg_win_pct': 0.79, 'avg_loss_pct': -0.88, 'worst_pct': -8.4, 't': 1.43} | 0.090 | 84.0 | 1/1 |
| half_up_open | us100 | {'trades': 640, 'win_pct': 58.0, 'avg_trade_pct': 0.018, 'avg_win_pct': 0.38, 'avg_loss_pct': -0.48, 'worst_pct': -4.9, 't': 0.76} | 0.052 | 73.0 | 1/1 |
| half_up_close | us100 | {'trades': 640, 'win_pct': 55.6, 'avg_trade_pct': 0.034, 'avg_win_pct': 0.71, 'avg_loss_pct': -0.82, 'worst_pct': -8.4, 't': 0.88} | 0.068 | 73.0 | 1/1 |
| half_open | us100 | {'trades': 743, 'win_pct': 57.9, 'avg_trade_pct': 0.029, 'avg_win_pct': 0.44, 'avg_loss_pct': -0.53, 'worst_pct': -4.9, 't': 1.2} | 0.063 | 82.0 | 1/1 |
| half_close | us100 | {'trades': 743, 'win_pct': 55.7, 'avg_trade_pct': 0.058, 'avg_win_pct': 0.81, 'avg_loss_pct': -0.89, 'worst_pct': -8.4, 't': 1.42} | 0.092 | 82.0 | 1/1 |
| low30_up_open | us100 | {'trades': 383, 'win_pct': 56.7, 'avg_trade_pct': 0.012, 'avg_win_pct': 0.4, 'avg_loss_pct': -0.5, 'worst_pct': -4.9, 't': 0.36} | 0.046 | 57.0 | 1/1 |
| low30_up_close | us100 | {'trades': 383, 'win_pct': 55.9, 'avg_trade_pct': 0.05, 'avg_win_pct': 0.78, 'avg_loss_pct': -0.87, 'worst_pct': -8.4, 't': 0.93} | 0.083 | 57.0 | 1/1 |
| low30_open | us100 | {'trades': 460, 'win_pct': 56.3, 'avg_trade_pct': 0.009, 'avg_win_pct': 0.46, 'avg_loss_pct': -0.57, 'worst_pct': -4.9, 't': 0.26} | 0.043 | 67.0 | 1/1 |
| low30_close | us100 | {'trades': 460, 'win_pct': 56.1, 'avg_trade_pct': 0.084, 'avg_win_pct': 0.88, 'avg_loss_pct': -0.94, 'worst_pct': -8.4, 't': 1.48} | 0.118 | 67.0 | 1/1 |
| any_up_open | us500_check | {'trades': 803, 'win_pct': 49.1, 'avg_trade_pct': 0.004, 'avg_win_pct': 0.4, 'avg_loss_pct': -0.38, 'worst_pct': -3.4, 't': 0.24} | 0.041 | 56.0 | 1/1 |
| any_up_close | us500_check | {'trades': 803, 'win_pct': 47.4, 'avg_trade_pct': -0.038, 'avg_win_pct': 0.63, 'avg_loss_pct': -0.64, 'worst_pct': -3.8, 't': -1.29} | -0.001 | 56.0 | 0/1 |
| any_open | us500_check | {'trades': 951, 'win_pct': 49.6, 'avg_trade_pct': -0.003, 'avg_win_pct': 0.45, 'avg_loss_pct': -0.45, 'worst_pct': -9.1, 't': -0.16} | 0.033 | 61.0 | 0/1 |
| any_close | us500_check | {'trades': 951, 'win_pct': 49.0, 'avg_trade_pct': -0.027, 'avg_win_pct': 0.69, 'avg_loss_pct': -0.72, 'worst_pct': -7.0, 't': -0.87} | 0.010 | 61.0 | 0/1 |
| down_up_open | us500_check | {'trades': 379, 'win_pct': 52.5, 'avg_trade_pct': 0.033, 'avg_win_pct': 0.4, 'avg_loss_pct': -0.37, 'worst_pct': -2.5, 't': 1.26} | 0.069 | 46.0 | 1/1 |
| down_up_close | us500_check | {'trades': 379, 'win_pct': 51.5, 'avg_trade_pct': 0.01, 'avg_win_pct': 0.65, 'avg_loss_pct': -0.67, 'worst_pct': -3.8, 't': 0.23} | 0.046 | 46.0 | 1/1 |
| down_open | us500_check | {'trades': 456, 'win_pct': 52.9, 'avg_trade_pct': 0.017, 'avg_win_pct': 0.46, 'avg_loss_pct': -0.48, 'worst_pct': -9.1, 't': 0.47} | 0.053 | 53.0 | 1/1 |
| down_close | us500_check | {'trades': 456, 'win_pct': 52.6, 'avg_trade_pct': 0.011, 'avg_win_pct': 0.72, 'avg_loss_pct': -0.78, 'worst_pct': -7.0, 't': 0.23} | 0.047 | 53.0 | 1/1 |
| half_up_open | us500_check | {'trades': 384, 'win_pct': 49.2, 'avg_trade_pct': 0.011, 'avg_win_pct': 0.4, 'avg_loss_pct': -0.37, 'worst_pct': -2.5, 't': 0.39} | 0.047 | 46.0 | 1/1 |
| half_up_close | us500_check | {'trades': 384, 'win_pct': 48.4, 'avg_trade_pct': -0.04, 'avg_win_pct': 0.64, 'avg_loss_pct': -0.68, 'worst_pct': -3.8, 't': -0.88} | -0.004 | 46.0 | 0/1 |
| half_open | us500_check | {'trades': 453, 'win_pct': 49.7, 'avg_trade_pct': -0.028, 'avg_win_pct': 0.44, 'avg_loss_pct': -0.49, 'worst_pct': -9.1, 't': -0.77} | 0.009 | 53.0 | 0/1 |
| half_close | us500_check | {'trades': 453, 'win_pct': 49.7, 'avg_trade_pct': -0.046, 'avg_win_pct': 0.7, 'avg_loss_pct': -0.79, 'worst_pct': -7.0, 't': -0.96} | -0.009 | 53.0 | 0/1 |
| low30_up_open | us500_check | {'trades': 230, 'win_pct': 50.0, 'avg_trade_pct': 0.006, 'avg_win_pct': 0.42, 'avg_loss_pct': -0.4, 'worst_pct': -2.5, 't': 0.17} | 0.042 | 36.0 | 1/1 |
| low30_up_close | us500_check | {'trades': 230, 'win_pct': 52.2, 'avg_trade_pct': 0.019, 'avg_win_pct': 0.69, 'avg_loss_pct': -0.71, 'worst_pct': -3.8, 't': 0.35} | 0.055 | 36.0 | 1/1 |
| low30_open | us500_check | {'trades': 275, 'win_pct': 50.9, 'avg_trade_pct': -0.039, 'avg_win_pct': 0.45, 'avg_loss_pct': -0.54, 'worst_pct': -9.1, 't': -0.78} | -0.002 | 42.0 | 0/1 |
| low30_close | us500_check | {'trades': 275, 'win_pct': 53.1, 'avg_trade_pct': 0.015, 'avg_win_pct': 0.75, 'avg_loss_pct': -0.82, 'worst_pct': -7.0, 't': 0.25} | 0.051 | 42.0 | 1/1 |
| any_up_open | gold | {'trades': 931, 'win_pct': 47.5, 'avg_trade_pct': -0.009, 'avg_win_pct': 0.45, 'avg_loss_pct': -0.42, 'worst_pct': -2.6, 't': -0.45} | 0.025 | 52.0 | 0/1 |
| any_up_close | gold | {'trades': 931, 'win_pct': 49.2, 'avg_trade_pct': -0.031, 'avg_win_pct': 0.68, 'avg_loss_pct': -0.72, 'worst_pct': -5.4, 't': -0.98} | 0.003 | 52.0 | 0/1 |
| any_open | gold | {'trades': 2000, 'win_pct': 47.5, 'avg_trade_pct': -0.019, 'avg_win_pct': 0.43, 'avg_loss_pct': -0.43, 'worst_pct': -5.5, 't': -1.3} | 0.015 | 100.0 | 0/1 |
| any_close | gold | {'trades': 2000, 'win_pct': 49.0, 'avg_trade_pct': -0.034, 'avg_win_pct': 0.67, 'avg_loss_pct': -0.71, 'worst_pct': -8.9, 't': -1.55} | -0.000 | 100.0 | 0/1 |
| down_up_open | gold | {'trades': 419, 'win_pct': 50.4, 'avg_trade_pct': 0.016, 'avg_win_pct': 0.46, 'avg_loss_pct': -0.43, 'worst_pct': -2.6, 't': 0.5} | 0.050 | 44.0 | 1/1 |
| down_up_close | gold | {'trades': 419, 'win_pct': 51.3, 'avg_trade_pct': -0.01, 'avg_win_pct': 0.68, 'avg_loss_pct': -0.73, 'worst_pct': -5.4, 't': -0.19} | 0.024 | 44.0 | 0/1 |
| down_open | gold | {'trades': 971, 'win_pct': 51.0, 'avg_trade_pct': -0.002, 'avg_win_pct': 0.44, 'avg_loss_pct': -0.46, 'worst_pct': -5.5, 't': -0.1} | 0.031 | 94.0 | 0/1 |
| down_close | gold | {'trades': 971, 'win_pct': 50.6, 'avg_trade_pct': -0.043, 'avg_win_pct': 0.65, 'avg_loss_pct': -0.75, 'worst_pct': -8.9, 't': -1.29} | -0.009 | 94.0 | 0/1 |
| half_up_open | gold | {'trades': 434, 'win_pct': 48.2, 'avg_trade_pct': -0.029, 'avg_win_pct': 0.41, 'avg_loss_pct': -0.43, 'worst_pct': -2.6, 't': -0.98} | 0.004 | 46.0 | 0/1 |
| half_up_close | gold | {'trades': 434, 'win_pct': 49.1, 'avg_trade_pct': -0.055, 'avg_win_pct': 0.67, 'avg_loss_pct': -0.75, 'worst_pct': -5.4, 't': -1.1} | -0.022 | 46.0 | 0/1 |
| half_open | gold | {'trades': 1006, 'win_pct': 50.2, 'avg_trade_pct': -0.017, 'avg_win_pct': 0.42, 'avg_loss_pct': -0.46, 'worst_pct': -5.5, 't': -0.78} | 0.016 | 96.0 | 0/1 |
| half_close | gold | {'trades': 1006, 'win_pct': 49.5, 'avg_trade_pct': -0.054, 'avg_win_pct': 0.65, 'avg_loss_pct': -0.75, 'worst_pct': -8.9, 't': -1.61} | -0.021 | 96.0 | 0/1 |
| low30_up_open | gold | {'trades': 242, 'win_pct': 50.4, 'avg_trade_pct': 0.009, 'avg_win_pct': 0.44, 'avg_loss_pct': -0.42, 'worst_pct': -2.0, 't': 0.2} | 0.041 | 36.0 | 1/1 |
| low30_up_close | gold | {'trades': 242, 'win_pct': 46.7, 'avg_trade_pct': -0.052, 'avg_win_pct': 0.67, 'avg_loss_pct': -0.68, 'worst_pct': -3.6, 't': -0.84} | -0.019 | 36.0 | 0/1 |
| low30_open | gold | {'trades': 595, 'win_pct': 51.6, 'avg_trade_pct': 0.003, 'avg_win_pct': 0.44, 'avg_loss_pct': -0.47, 'worst_pct': -5.5, 't': 0.09} | 0.036 | 82.0 | 1/1 |
| low30_close | gold | {'trades': 595, 'win_pct': 49.2, 'avg_trade_pct': -0.039, 'avg_win_pct': 0.65, 'avg_loss_pct': -0.71, 'worst_pct': -8.9, 't': -0.95} | -0.006 | 82.0 | 0/1 |

Qualified on dev: []

END OF ROUND
