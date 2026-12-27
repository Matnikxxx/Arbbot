# MOMENTUM

Round 17, pre-registered 2026-12-27 before its results. The user now asks for a trade every week and +10% in 2026 and drops the win-rate condition. 12 momentum rules on US100, gold and nine forex pairs = 36 trials. Dev 2011-2018: t >= 2 (weekly sums), positive after costs, most markets ahead. Only then 2019 onward and 2026 are read; 2026 is a condition checked last, never used to choose. Cumulative trials 477. [Experimental]

| Rule | Set | Dev summary | Before costs, average % | Weeks with a trade % | Markets ahead |
|---|---|---|---|---|---|
| noise1.0 | us100 | {'trades': 1836, 'win_pct': 31.2, 'avg_trade_pct': -0.023, 'avg_win_pct': 0.45, 'avg_loss_pct': -0.24, 'worst_pct': -2.3, 't': -2.19} | 0.039 | 98.0 | 0/1 |
| noise1.0_long | us100 | {'trades': 949, 'win_pct': 32.2, 'avg_trade_pct': -0.021, 'avg_win_pct': 0.37, 'avg_loss_pct': -0.21, 'worst_pct': -1.1, 't': -1.75} | 0.040 | 85.0 | 0/1 |
| noise1.5 | us100 | {'trades': 1125, 'win_pct': 34.0, 'avg_trade_pct': -0.016, 'avg_win_pct': 0.44, 'avg_loss_pct': -0.25, 'worst_pct': -1.7, 't': -1.16} | 0.046 | 85.0 | 0/1 |
| noise1.5_long | us100 | {'trades': 530, 'win_pct': 37.4, 'avg_trade_pct': -0.004, 'avg_win_pct': 0.33, 'avg_loss_pct': -0.2, 'worst_pct': -1.1, 't': -0.23} | 0.057 | 64.0 | 0/1 |
| orb5 | us100 | {'trades': 1934, 'win_pct': 20.7, 'avg_trade_pct': -0.032, 'avg_win_pct': 0.73, 'avg_loss_pct': -0.23, 'worst_pct': -1.1, 't': -2.94} | 0.029 | 100.0 | 0/1 |
| orb15 | us100 | {'trades': 1936, 'win_pct': 27.4, 'avg_trade_pct': -0.053, 'avg_win_pct': 0.66, 'avg_loss_pct': -0.32, 'worst_pct': -1.6, 't': -4.29} | 0.008 | 100.0 | 0/1 |
| orb30 | us100 | {'trades': 1947, 'win_pct': 33.6, 'avg_trade_pct': -0.04, 'avg_win_pct': 0.61, 'avg_loss_pct': -0.37, 'worst_pct': -2.1, 't': -3.14} | 0.021 | 100.0 | 0/1 |
| last30 | us100 | {'trades': 1952, 'win_pct': 36.3, 'avg_trade_pct': -0.053, 'avg_win_pct': 0.15, 'avg_loss_pct': -0.17, 'worst_pct': -2.8, 't': -8.61} | 0.008 | 100.0 | 0/1 |
| trend20 | us100 | {'trades': 96, 'win_pct': 30.2, 'avg_trade_pct': -1.147, 'avg_win_pct': 2.55, 'avg_loss_pct': -2.75, 'worst_pct': -6.6, 't': -3.54} | -0.713 | 23.0 | 0/1 |
| trend20_long | us100 | {'trades': 54, 'win_pct': 37.0, 'avg_trade_pct': -0.287, 'avg_win_pct': 3.01, 'avg_loss_pct': -2.22, 'worst_pct': -5.7, 't': -0.64} | 0.223 | 13.0 | 0/1 |
| trend55 | us100 | {'trades': 41, 'win_pct': 26.8, 'avg_trade_pct': -1.632, 'avg_win_pct': 4.26, 'avg_loss_pct': -3.79, 'worst_pct': -10.3, 't': -2.23} | -0.770 | 10.0 | 0/1 |
| trend55_long | us100 | {'trades': 30, 'win_pct': 30.0, 'avg_trade_pct': -0.54, 'avg_win_pct': 4.73, 'avg_loss_pct': -2.8, 'worst_pct': -5.9, 't': -0.69} | 0.375 | 7.0 | 0/1 |
| noise1.0 | gold | {'trades': 2026, 'win_pct': 30.3, 'avg_trade_pct': -0.031, 'avg_win_pct': 0.37, 'avg_loss_pct': -0.21, 'worst_pct': -2.1, 't': -3.45} | 0.009 | 99.0 | 0/1 |
| noise1.0_long | gold | {'trades': 995, 'win_pct': 30.6, 'avg_trade_pct': -0.029, 'avg_win_pct': 0.36, 'avg_loss_pct': -0.2, 'worst_pct': -2.1, 't': -2.35} | 0.011 | 84.0 | 0/1 |
| noise1.5 | gold | {'trades': 1333, 'win_pct': 29.8, 'avg_trade_pct': -0.022, 'avg_win_pct': 0.4, 'avg_loss_pct': -0.2, 'worst_pct': -2.0, 't': -1.94} | 0.018 | 95.0 | 0/1 |
| noise1.5_long | gold | {'trades': 644, 'win_pct': 31.5, 'avg_trade_pct': -0.002, 'avg_win_pct': 0.38, 'avg_loss_pct': -0.18, 'worst_pct': -1.0, 't': -0.1} | 0.038 | 69.0 | 0/1 |
| orb5 | gold | {'trades': 1986, 'win_pct': 9.9, 'avg_trade_pct': -0.03, 'avg_win_pct': 0.71, 'avg_loss_pct': -0.11, 'worst_pct': -0.7, 't': -4.45} | 0.009 | 100.0 | 0/1 |
| orb15 | gold | {'trades': 1987, 'win_pct': 14.9, 'avg_trade_pct': -0.036, 'avg_win_pct': 0.65, 'avg_loss_pct': -0.16, 'worst_pct': -0.8, 't': -4.61} | 0.004 | 100.0 | 0/1 |
| orb30 | gold | {'trades': 1985, 'win_pct': 23.6, 'avg_trade_pct': -0.039, 'avg_win_pct': 0.57, 'avg_loss_pct': -0.23, 'worst_pct': -1.3, 't': -4.29} | 0.000 | 100.0 | 0/1 |
| last30 | gold | {'trades': 1997, 'win_pct': 29.0, 'avg_trade_pct': -0.043, 'avg_win_pct': 0.08, 'avg_loss_pct': -0.09, 'worst_pct': -1.9, 't': -16.89} | -0.004 | 100.0 | 0/1 |
| trend20 | gold | {'trades': 88, 'win_pct': 33.0, 'avg_trade_pct': -0.168, 'avg_win_pct': 3.35, 'avg_loss_pct': -1.9, 'worst_pct': -4.9, 't': -0.49} | 0.264 | 21.0 | 0/1 |
| trend20_long | gold | {'trades': 41, 'win_pct': 34.1, 'avg_trade_pct': 0.092, 'avg_win_pct': 3.89, 'avg_loss_pct': -1.87, 'worst_pct': -4.9, 't': 0.16} | 0.545 | 10.0 | 1/1 |
| trend55 | gold | {'trades': 41, 'win_pct': 34.1, 'avg_trade_pct': -0.892, 'avg_win_pct': 3.98, 'avg_loss_pct': -3.42, 'worst_pct': -6.4, 't': -1.28} | -0.158 | 10.0 | 0/1 |
| trend55_long | gold | {'trades': 20, 'win_pct': 35.0, 'avg_trade_pct': -0.73, 'avg_win_pct': 4.18, 'avg_loss_pct': -3.37, 'worst_pct': -6.0, 't': -0.76} | -0.035 | 5.0 | 0/1 |
| noise1.0 | forex | {'trades': 24084, 'win_pct': 27.7, 'avg_trade_pct': -0.016, 'avg_win_pct': 0.18, 'avg_loss_pct': -0.09, 'worst_pct': -1.6, 't': -8.06} | -0.003 | 100.0 | 0/9 |
| noise1.0_long | forex | {'trades': 12232, 'win_pct': 27.3, 'avg_trade_pct': -0.016, 'avg_win_pct': 0.19, 'avg_loss_pct': -0.09, 'worst_pct': -1.4, 't': -5.99} | -0.003 | 100.0 | 0/9 |
| noise1.5 | forex | {'trades': 15264, 'win_pct': 29.1, 'avg_trade_pct': -0.016, 'avg_win_pct': 0.17, 'avg_loss_pct': -0.09, 'worst_pct': -1.6, 't': -6.03} | -0.003 | 100.0 | 0/9 |
| noise1.5_long | forex | {'trades': 7722, 'win_pct': 28.5, 'avg_trade_pct': -0.018, 'avg_win_pct': 0.17, 'avg_loss_pct': -0.09, 'worst_pct': -1.4, 't': -4.76} | -0.005 | 100.0 | 0/9 |
| orb5 | forex | {'trades': 18018, 'win_pct': 10.5, 'avg_trade_pct': -0.011, 'avg_win_pct': 0.4, 'avg_loss_pct': -0.06, 'worst_pct': -1.0, 't': -5.91} | 0.002 | 100.0 | 0/9 |
| orb15 | forex | {'trades': 18173, 'win_pct': 16.1, 'avg_trade_pct': -0.011, 'avg_win_pct': 0.37, 'avg_loss_pct': -0.08, 'worst_pct': -0.9, 't': -5.21} | 0.002 | 100.0 | 0/9 |
| orb30 | forex | {'trades': 18248, 'win_pct': 21.3, 'avg_trade_pct': -0.01, 'avg_win_pct': 0.35, 'avg_loss_pct': -0.11, 'worst_pct': -1.3, 't': -4.24} | 0.002 | 100.0 | 0/9 |
| last30 | forex | {'trades': 18364, 'win_pct': 41.0, 'avg_trade_pct': -0.013, 'avg_win_pct': 0.06, 'avg_loss_pct': -0.06, 'worst_pct': -1.0, 't': -17.05} | -0.001 | 100.0 | 0/9 |
| trend20 | forex | {'trades': 822, 'win_pct': 32.1, 'avg_trade_pct': -0.245, 'avg_win_pct': 1.81, 'avg_loss_pct': -1.22, 'worst_pct': -17.1, 't': -3.04} | -0.106 | 85.0 | 1/9 |
| trend20_long | forex | {'trades': 410, 'win_pct': 33.7, 'avg_trade_pct': -0.293, 'avg_win_pct': 1.66, 'avg_loss_pct': -1.28, 'worst_pct': -17.1, 't': -2.73} | -0.158 | 64.0 | 2/9 |
| trend55 | forex | {'trades': 342, 'win_pct': 34.2, 'avg_trade_pct': -0.462, 'avg_win_pct': 2.13, 'avg_loss_pct': -1.81, 'worst_pct': -17.1, 't': -2.83} | -0.204 | 52.0 | 3/9 |
| trend55_long | forex | {'trades': 166, 'win_pct': 35.5, 'avg_trade_pct': -0.498, 'avg_win_pct': 1.83, 'avg_loss_pct': -1.78, 'worst_pct': -17.1, 't': -2.49} | -0.243 | 34.0 | 2/9 |

Qualified on dev: []

END OF ROUND
