# SPOT DIPS

Round 22, pre-registered 2026-12-27 before its results. The user wants 50 to 60% wins, a trade nearly every week and +10% in 2026 on US100 or US30. Buy after one lower close, or a close in the lower half of the day, and hold until the bounce; optionally the mirror image short. 12 rules x 4 sets = 48 trials on daily QQQ and DIA bars standing in for US100 and US30. Dev 2000-2018: t >= 2, 55% wins, positive, most markets ahead, a trade in at least 75% of weeks; of those the busiest. Test 2019 onward: t >= 1.65, 55% wins. Costs 0.02% a round trip (about twice today's US100 spread) plus 6% a year overnight fee on both sides. The next-open fill is reported beside it. Test years seen under related rules. Cumulative trials 586. [Experimental]

| Rule | Set | Dev summary | Before costs, average % | Weeks with a trade % | Markets ahead |
|---|---|---|---|---|---|
| down1_higher | us100_buy | {'trades': 833, 'win_pct': 68.5, 'avg_trade_pct': 0.033, 'avg_win_pct': 0.77, 'avg_loss_pct': -1.57, 'worst_pct': -10.7, 't': 0.63} | 0.097 | 60.0 | 1/1 |
| down1_higher_notrend | us100_buy | {'trades': 1191, 'win_pct': 66.9, 'avg_trade_pct': 0.016, 'avg_win_pct': 1.01, 'avg_loss_pct': -2.0, 'worst_pct': -13.0, 't': 0.27} | 0.081 | 86.0 | 1/1 |
| down1_ma5 | us100_buy | {'trades': 762, 'win_pct': 68.9, 'avg_trade_pct': 0.082, 'avg_win_pct': 0.82, 'avg_loss_pct': -1.56, 'worst_pct': -12.7, 't': 1.34} | 0.161 | 55.0 | 1/1 |
| down1_ma5_notrend | us100_buy | {'trades': 1035, 'win_pct': 68.1, 'avg_trade_pct': 0.044, 'avg_win_pct': 1.08, 'avg_loss_pct': -2.17, 'worst_pct': -24.0, 't': 0.59} | 0.127 | 76.0 | 1/1 |
| down1_high | us100_buy | {'trades': 575, 'win_pct': 67.8, 'avg_trade_pct': 0.043, 'avg_win_pct': 1.13, 'avg_loss_pct': -2.26, 'worst_pct': -15.2, 't': 0.47} | 0.154 | 50.0 | 1/1 |
| down1_high_notrend | us100_buy | {'trades': 798, 'win_pct': 67.8, 'avg_trade_pct': 0.052, 'avg_win_pct': 1.5, 'avg_loss_pct': -2.99, 'worst_pct': -24.0, 't': 0.48} | 0.164 | 69.0 | 1/1 |
| half_higher | us100_buy | {'trades': 877, 'win_pct': 69.6, 'avg_trade_pct': 0.059, 'avg_win_pct': 0.77, 'avg_loss_pct': -1.57, 'worst_pct': -10.7, 't': 1.14} | 0.123 | 61.0 | 1/1 |
| half_higher_notrend | us100_buy | {'trades': 1265, 'win_pct': 68.1, 'avg_trade_pct': 0.118, 'avg_win_pct': 1.12, 'avg_loss_pct': -2.03, 'worst_pct': -13.0, 't': 1.93} | 0.182 | 85.0 | 1/1 |
| half_ma5 | us100_buy | {'trades': 791, 'win_pct': 65.4, 'avg_trade_pct': 0.072, 'avg_win_pct': 0.85, 'avg_loss_pct': -1.4, 'worst_pct': -12.7, 't': 1.18} | 0.149 | 55.0 | 1/1 |
| half_ma5_notrend | us100_buy | {'trades': 1072, 'win_pct': 65.9, 'avg_trade_pct': 0.108, 'avg_win_pct': 1.17, 'avg_loss_pct': -1.95, 'worst_pct': -21.1, 't': 1.45} | 0.189 | 76.0 | 1/1 |
| half_high | us100_buy | {'trades': 569, 'win_pct': 67.1, 'avg_trade_pct': 0.094, 'avg_win_pct': 1.22, 'avg_loss_pct': -2.21, 'worst_pct': -12.7, 't': 1.02} | 0.208 | 50.0 | 1/1 |
| half_high_notrend | us100_buy | {'trades': 793, 'win_pct': 67.5, 'avg_trade_pct': 0.158, 'avg_win_pct': 1.66, 'avg_loss_pct': -2.96, 'worst_pct': -24.3, 't': 1.39} | 0.272 | 69.0 | 1/1 |
| down1_higher | us100_both | {'trades': 1169, 'win_pct': 66.0, 'avg_trade_pct': 0.049, 'avg_win_pct': 1.1, 'avg_loss_pct': -1.99, 'worst_pct': -11.4, 't': 0.8} | 0.114 | 84.0 | 2/2 |
| down1_higher_notrend | us100_both | {'trades': 2386, 'win_pct': 63.2, 'avg_trade_pct': -0.008, 'avg_win_pct': 1.12, 'avg_loss_pct': -1.95, 'worst_pct': -13.0, 't': -0.19} | 0.060 | 95.0 | 1/2 |
| down1_ma5 | us100_both | {'trades': 1068, 'win_pct': 67.2, 'avg_trade_pct': 0.176, 'avg_win_pct': 1.22, 'avg_loss_pct': -1.96, 'worst_pct': -23.2, 't': 2.35} | 0.259 | 77.0 | 2/2 |
| down1_ma5_notrend | us100_both | {'trades': 1991, 'win_pct': 64.8, 'avg_trade_pct': 0.036, 'avg_win_pct': 1.26, 'avg_loss_pct': -2.21, 'worst_pct': -24.0, 't': 0.68} | 0.127 | 95.0 | 2/2 |
| down1_high | us100_both | {'trades': 826, 'win_pct': 66.3, 'avg_trade_pct': 0.183, 'avg_win_pct': 1.67, 'avg_loss_pct': -2.75, 'worst_pct': -23.2, 't': 1.72} | 0.295 | 71.0 | 2/2 |
| down1_high_notrend | us100_both | {'trades': 1583, 'win_pct': 63.1, 'avg_trade_pct': 0.04, 'avg_win_pct': 1.73, 'avg_loss_pct': -2.84, 'worst_pct': -24.0, 't': 0.56} | 0.158 | 92.0 | 2/2 |
| half_higher | us100_both | {'trades': 1269, 'win_pct': 67.8, 'avg_trade_pct': 0.147, 'avg_win_pct': 1.16, 'avg_loss_pct': -2.0, 'worst_pct': -12.1, 't': 2.42} | 0.211 | 86.0 | 2/2 |
| half_higher_notrend | us100_both | {'trades': 2624, 'win_pct': 64.5, 'avg_trade_pct': 0.094, 'avg_win_pct': 1.21, 'avg_loss_pct': -1.94, 'worst_pct': -13.0, 't': 2.41} | 0.162 | 97.0 | 2/2 |
| half_ma5 | us100_both | {'trades': 1138, 'win_pct': 64.9, 'avg_trade_pct': 0.206, 'avg_win_pct': 1.28, 'avg_loss_pct': -1.77, 'worst_pct': -23.2, 't': 2.85} | 0.286 | 79.0 | 2/2 |
| half_ma5_notrend | us100_both | {'trades': 2133, 'win_pct': 63.6, 'avg_trade_pct': 0.111, 'avg_win_pct': 1.33, 'avg_loss_pct': -2.02, 'worst_pct': -23.2, 't': 2.19} | 0.198 | 95.0 | 2/2 |
| half_high | us100_both | {'trades': 829, 'win_pct': 66.2, 'avg_trade_pct': 0.244, 'avg_win_pct': 1.81, 'avg_loss_pct': -2.83, 'worst_pct': -23.2, 't': 2.21} | 0.358 | 72.0 | 2/2 |
| half_high_notrend | us100_both | {'trades': 1601, 'win_pct': 63.2, 'avg_trade_pct': 0.115, 'avg_win_pct': 1.87, 'avg_loss_pct': -2.89, 'worst_pct': -24.3, 't': 1.61} | 0.235 | 92.0 | 2/2 |
| down1_higher | us100_us30_buy | {'trades': 1703, 'win_pct': 67.9, 'avg_trade_pct': 0.015, 'avg_win_pct': 0.64, 'avg_loss_pct': -1.32, 'worst_pct': -10.7, 't': 0.42} | 0.079 | 75.0 | 1/2 |
| down1_higher_notrend | us100_us30_buy | {'trades': 2402, 'win_pct': 67.4, 'avg_trade_pct': 0.038, 'avg_win_pct': 0.86, 'avg_loss_pct': -1.66, 'worst_pct': -13.0, 't': 0.91} | 0.102 | 96.0 | 2/2 |
| down1_ma5 | us100_us30_buy | {'trades': 1558, 'win_pct': 67.9, 'avg_trade_pct': 0.044, 'avg_win_pct': 0.69, 'avg_loss_pct': -1.33, 'worst_pct': -12.7, 't': 1.01} | 0.124 | 71.0 | 2/2 |
| down1_ma5_notrend | us100_us30_buy | {'trades': 2074, 'win_pct': 68.0, 'avg_trade_pct': 0.042, 'avg_win_pct': 0.91, 'avg_loss_pct': -1.81, 'worst_pct': -24.0, 't': 0.79} | 0.125 | 88.0 | 2/2 |
| down1_high | us100_us30_buy | {'trades': 1188, 'win_pct': 67.2, 'avg_trade_pct': 0.014, 'avg_win_pct': 0.94, 'avg_loss_pct': -1.87, 'worst_pct': -15.2, 't': 0.22} | 0.124 | 66.0 | 1/2 |
| down1_high_notrend | us100_us30_buy | {'trades': 1627, 'win_pct': 67.7, 'avg_trade_pct': 0.064, 'avg_win_pct': 1.26, 'avg_loss_pct': -2.44, 'worst_pct': -24.0, 't': 0.83} | 0.174 | 83.0 | 2/2 |
| half_higher | us100_us30_buy | {'trades': 1829, 'win_pct': 67.7, 'avg_trade_pct': 0.03, 'avg_win_pct': 0.65, 'avg_loss_pct': -1.27, 'worst_pct': -10.7, 't': 0.86} | 0.094 | 75.0 | 2/2 |
| half_higher_notrend | us100_us30_buy | {'trades': 2564, 'win_pct': 67.6, 'avg_trade_pct': 0.087, 'avg_win_pct': 0.91, 'avg_loss_pct': -1.64, 'worst_pct': -13.0, 't': 2.03} | 0.151 | 95.0 | 2/2 |
| half_ma5 | us100_us30_buy | {'trades': 1670, 'win_pct': 63.8, 'avg_trade_pct': 0.04, 'avg_win_pct': 0.7, 'avg_loss_pct': -1.12, 'worst_pct': -12.7, 't': 0.99} | 0.117 | 72.0 | 2/2 |
| half_ma5_notrend | us100_us30_buy | {'trades': 2200, 'win_pct': 65.0, 'avg_trade_pct': 0.071, 'avg_win_pct': 0.95, 'avg_loss_pct': -1.57, 'worst_pct': -21.1, 't': 1.37} | 0.150 | 88.0 | 2/2 |
| half_high | us100_us30_buy | {'trades': 1186, 'win_pct': 66.9, 'avg_trade_pct': 0.042, 'avg_win_pct': 0.98, 'avg_loss_pct': -1.86, 'worst_pct': -12.7, 't': 0.67} | 0.155 | 66.0 | 1/2 |
| half_high_notrend | us100_us30_buy | {'trades': 1616, 'win_pct': 67.5, 'avg_trade_pct': 0.117, 'avg_win_pct': 1.33, 'avg_loss_pct': -2.41, 'worst_pct': -24.3, 't': 1.47} | 0.229 | 82.0 | 2/2 |
| down1_higher | us100_us30_both | {'trades': 2372, 'win_pct': 65.6, 'avg_trade_pct': 0.039, 'avg_win_pct': 0.92, 'avg_loss_pct': -1.65, 'worst_pct': -11.4, 't': 0.92} | 0.104 | 96.0 | 3/4 |
| down1_higher_notrend | us100_us30_both | {'trades': 4808, 'win_pct': 63.2, 'avg_trade_pct': 0.002, 'avg_win_pct': 0.94, 'avg_loss_pct': -1.61, 'worst_pct': -13.0, 't': 0.06} | 0.069 | 99.0 | 2/4 |
| down1_ma5 | us100_us30_both | {'trades': 2156, 'win_pct': 66.3, 'avg_trade_pct': 0.109, 'avg_win_pct': 1.02, 'avg_loss_pct': -1.68, 'worst_pct': -23.2, 't': 2.02} | 0.192 | 91.0 | 4/4 |
| down1_ma5_notrend | us100_us30_both | {'trades': 3994, 'win_pct': 64.0, 'avg_trade_pct': 0.012, 'avg_win_pct': 1.06, 'avg_loss_pct': -1.85, 'worst_pct': -24.0, 't': 0.32} | 0.103 | 99.0 | 3/4 |
| down1_high | us100_us30_both | {'trades': 1678, 'win_pct': 65.5, 'avg_trade_pct': 0.086, 'avg_win_pct': 1.35, 'avg_loss_pct': -2.31, 'worst_pct': -23.2, 't': 1.16} | 0.198 | 86.0 | 3/4 |
| down1_high_notrend | us100_us30_both | {'trades': 3220, 'win_pct': 62.7, 'avg_trade_pct': 0.013, 'avg_win_pct': 1.43, 'avg_loss_pct': -2.37, 'worst_pct': -24.0, 't': 0.27} | 0.130 | 98.0 | 3/4 |
| half_higher | us100_us30_both | {'trades': 2595, 'win_pct': 66.0, 'avg_trade_pct': 0.078, 'avg_win_pct': 0.95, 'avg_loss_pct': -1.62, 'worst_pct': -12.1, 't': 1.91} | 0.143 | 95.0 | 4/4 |
| half_higher_notrend | us100_us30_both | {'trades': 5314, 'win_pct': 63.6, 'avg_trade_pct': 0.051, 'avg_win_pct': 0.99, 'avg_loss_pct': -1.6, 'worst_pct': -13.0, 't': 1.84} | 0.118 | 100.0 | 3/4 |
| half_ma5 | us100_us30_both | {'trades': 2346, 'win_pct': 63.2, 'avg_trade_pct': 0.113, 'avg_win_pct': 1.03, 'avg_loss_pct': -1.47, 'worst_pct': -23.2, 't': 2.27} | 0.193 | 91.0 | 4/4 |
| half_ma5_notrend | us100_us30_both | {'trades': 4359, 'win_pct': 62.5, 'avg_trade_pct': 0.052, 'avg_win_pct': 1.09, 'avg_loss_pct': -1.67, 'worst_pct': -23.2, 't': 1.44} | 0.138 | 99.0 | 3/4 |
| half_high | us100_us30_both | {'trades': 1690, 'win_pct': 65.3, 'avg_trade_pct': 0.101, 'avg_win_pct': 1.42, 'avg_loss_pct': -2.38, 'worst_pct': -23.2, 't': 1.34} | 0.215 | 85.0 | 2/4 |
| half_high_notrend | us100_us30_both | {'trades': 3245, 'win_pct': 62.7, 'avg_trade_pct': 0.043, 'avg_win_pct': 1.5, 'avg_loss_pct': -2.41, 'worst_pct': -24.3, 't': 0.87} | 0.161 | 98.0 | 3/4 |

Qualified on dev: [('us100_both', 'half_higher_notrend'), ('us100_us30_buy', 'half_higher_notrend'), ('us100_us30_both', 'down1_ma5')]

## us100_both: half_higher_notrend

- dev: {'trades': 2624, 'win_pct': 64.5, 'avg_trade_pct': 0.094, 'avg_win_pct': 1.21, 'avg_loss_pct': -1.94, 'worst_pct': -13.0, 't': 2.41}, weeks 97.0%
- test: {'trades': 1110, 'win_pct': 64.0, 'avg_trade_pct': 0.078, 'avg_win_pct': 1.12, 'avg_loss_pct': -1.78, 'worst_pct': -10.4, 't': 1.38}, weeks 99.0%
- y2026: {'trades': 131, 'win_pct': 58.8, 'avg_trade_pct': -0.092, 'avg_win_pct': 1.18, 'avg_loss_pct': -1.9, 'worst_pct': -9.7, 't': -0.76}, weeks 96.0%
- filled at the next open, dev: {'trades': 2624, 'win_pct': 55.4, 'avg_trade_pct': 0.064, 'avg_win_pct': 1.4, 'avg_loss_pct': -1.6, 'worst_pct': -13.7, 't': 1.56}
- filled at the next open, test: {'trades': 1110, 'win_pct': 55.6, 'avg_trade_pct': 0.08, 'avg_win_pct': 1.29, 'avg_loss_pct': -1.43, 'worst_pct': -9.3, 't': 1.53}
- filled at the next open, y2026: {'trades': 131, 'win_pct': 51.1, 'avg_trade_pct': 0.061, 'avg_win_pct': 1.36, 'avg_loss_pct': -1.3, 'worst_pct': -9.3, 't': 0.4}
- {'2000': (141, np.float64(77.22)), '2001': (149, np.float64(84.72)), '2002': (135, np.float64(4.65)), '2003': (146, np.float64(23.07)), '2004': (139, np.float64(2.66)), '2005': (135, np.float64(-3.7)), '2006': (135, np.float64(-13.59)), '2007': (140, np.float64(12.77)), '2008': (150, np.float64(76.05)), '2009': (135, np.float64(3.0)), '2010': (135, np.float64(15.88)), '2011': (131, np.float64(0.89)), '2012': (132, np.float64(-3.5)), '2013': (142, np.float64(-10.07)), '2014': (133, np.float64(-4.69)), '2015': (134, np.float64(-17.96)), '2016': (143, np.float64(14.77)), '2017': (136, np.float64(-1.14)), '2018': (133, np.float64(-13.69)), '2019': (138, np.float64(-4.93)), '2020': (152, np.float64(71.07)), '2021': (137, np.float64(12.89)), '2022': (133, np.float64(23.34)), '2023': (138, np.float64(-6.78)), '2024': (138, np.float64(-18.75)), '2025': (143, np.float64(26.14)), '2026': (132, np.float64(-13.15))}
- {'2025-01': (13, np.float64(1.15)), '2025-02': (8, np.float64(-2.72)), '2025-03': (13, np.float64(17.49)), '2025-04': (12, np.float64(6.92)), '2025-05': (11, np.float64(-0.01)), '2025-06': (11, np.float64(5.07)), '2025-07': (14, np.float64(-2.55)), '2025-08': (13, np.float64(3.22)), '2025-09': (10, np.float64(-4.04)), '2025-10': (15, np.float64(5.38)), '2025-11': (10, np.float64(-2.91)), '2025-12': (13, np.float64(-0.84)), '2026-01': (10, np.float64(-2.67)), '2026-02': (12, np.float64(1.81)), '2026-03': (12, np.float64(-1.53)), '2026-04': (8, np.float64(-7.05)), '2026-05': (9, np.float64(-4.37)), '2026-06': (12, np.float64(2.14)), '2026-07': (13, np.float64(1.89)), '2026-08': (11, np.float64(-6.54)), '2026-09': (11, np.float64(-2.21)), '2026-10': (14, np.float64(6.33)), '2026-11': (12, np.float64(1.64)), '2026-12': (8, np.float64(-2.56))}
- {'2026-11-30/2026-12-06': (2, np.float64(-3.23)), '2026-12-07/2026-12-13': (3, np.float64(3.08)), '2026-12-14/2026-12-20': (2, np.float64(2.4)), '2026-12-21/2026-12-27': (1, np.float64(-4.81))}

## us100_us30_buy: half_higher_notrend

- dev: {'trades': 2564, 'win_pct': 67.6, 'avg_trade_pct': 0.087, 'avg_win_pct': 0.91, 'avg_loss_pct': -1.64, 'worst_pct': -13.0, 't': 2.03}, weeks 95.0%
- test: {'trades': 1091, 'win_pct': 68.6, 'avg_trade_pct': 0.187, 'avg_win_pct': 0.9, 'avg_loss_pct': -1.36, 'worst_pct': -10.4, 't': 3.18}, weeks 95.0%
- y2026: {'trades': 134, 'win_pct': 60.4, 'avg_trade_pct': -0.024, 'avg_win_pct': 0.83, 'avg_loss_pct': -1.33, 'worst_pct': -5.2, 't': -0.24}, weeks 96.0%
- filled at the next open, dev: {'trades': 2564, 'win_pct': 58.9, 'avg_trade_pct': 0.069, 'avg_win_pct': 1.06, 'avg_loss_pct': -1.35, 'worst_pct': -13.7, 't': 1.53}
- filled at the next open, test: {'trades': 1091, 'win_pct': 60.1, 'avg_trade_pct': 0.184, 'avg_win_pct': 1.05, 'avg_loss_pct': -1.13, 'worst_pct': -8.8, 't': 3.22}
- filled at the next open, y2026: {'trades': 134, 'win_pct': 53.0, 'avg_trade_pct': 0.125, 'avg_win_pct': 1.09, 'avg_loss_pct': -0.96, 'worst_pct': -3.5, 't': 1.12}
- {'2000': (138, np.float64(5.94)), '2001': (154, np.float64(47.44)), '2002': (132, np.float64(-25.23)), '2003': (144, np.float64(37.17)), '2004': (139, np.float64(20.19)), '2005': (143, np.float64(0.62)), '2006': (128, np.float64(-5.85)), '2007': (132, np.float64(27.11)), '2008': (143, np.float64(8.94)), '2009': (137, np.float64(51.22)), '2010': (141, np.float64(29.41)), '2011': (123, np.float64(3.98)), '2012': (118, np.float64(-1.63)), '2013': (136, np.float64(18.17)), '2014': (125, np.float64(6.88)), '2015': (132, np.float64(-8.54)), '2016': (137, np.float64(24.12)), '2017': (129, np.float64(15.77)), '2018': (134, np.float64(-28.49)), '2019': (134, np.float64(25.47)), '2020': (161, np.float64(91.65)), '2021': (139, np.float64(29.44)), '2022': (126, np.float64(1.23)), '2023': (124, np.float64(23.6)), '2024': (134, np.float64(1.31)), '2025': (137, np.float64(36.08)), '2026': (136, np.float64(-4.61))}
- {'2025-01': (13, np.float64(5.24)), '2025-02': (10, np.float64(-3.4)), '2025-03': (12, np.float64(5.28)), '2025-04': (9, np.float64(1.45)), '2025-05': (13, np.float64(11.5)), '2025-06': (12, np.float64(6.15)), '2025-07': (12, np.float64(3.72)), '2025-08': (11, np.float64(0.96)), '2025-09': (13, np.float64(4.01)), '2025-10': (11, np.float64(3.73)), '2025-11': (10, np.float64(-5.45)), '2025-12': (11, np.float64(2.88)), '2026-01': (12, np.float64(-1.71)), '2026-02': (10, np.float64(1.73)), '2026-03': (15, np.float64(-9.73)), '2026-04': (8, np.float64(6.8)), '2026-05': (10, np.float64(5.66)), '2026-06': (15, np.float64(1.39)), '2026-07': (13, np.float64(-0.94)), '2026-08': (11, np.float64(-1.66)), '2026-09': (12, np.float64(-2.48)), '2026-10': (12, np.float64(-1.67)), '2026-11': (12, np.float64(-1.13)), '2026-12': (6, np.float64(-0.88))}
- {'2026-11-30/2026-12-06': (1, np.float64(0.3)), '2026-12-07/2026-12-13': (3, np.float64(0.33)), '2026-12-14/2026-12-20': (2, np.float64(-1.51))}

## us100_us30_both: down1_ma5

- dev: {'trades': 2156, 'win_pct': 66.3, 'avg_trade_pct': 0.109, 'avg_win_pct': 1.02, 'avg_loss_pct': -1.68, 'worst_pct': -23.2, 't': 2.02}, weeks 91.0%
- test: {'trades': 866, 'win_pct': 64.1, 'avg_trade_pct': 0.04, 'avg_win_pct': 0.96, 'avg_loss_pct': -1.6, 'worst_pct': -16.3, 't': 0.5}, weeks 92.0%
- y2026: {'trades': 107, 'win_pct': 59.8, 'avg_trade_pct': -0.194, 'avg_win_pct': 0.97, 'avg_loss_pct': -1.92, 'worst_pct': -9.7, 't': -0.92}, weeks 88.0%
- filled at the next open, dev: {'trades': 2156, 'win_pct': 59.7, 'avg_trade_pct': 0.091, 'avg_win_pct': 1.16, 'avg_loss_pct': -1.49, 'worst_pct': -21.8, 't': 1.66}
- filled at the next open, test: {'trades': 866, 'win_pct': 60.5, 'avg_trade_pct': 0.103, 'avg_win_pct': 1.09, 'avg_loss_pct': -1.41, 'worst_pct': -11.5, 't': 1.45}
- filled at the next open, y2026: {'trades': 107, 'win_pct': 57.9, 'avg_trade_pct': -0.084, 'avg_win_pct': 1.08, 'avg_loss_pct': -1.69, 'worst_pct': -9.3, 't': -0.44}
- {'2000': (112, np.float64(20.52)), '2001': (108, np.float64(30.85)), '2002': (113, np.float64(43.92)), '2003': (117, np.float64(23.26)), '2004': (118, np.float64(-5.7)), '2005': (122, np.float64(-20.57)), '2006': (104, np.float64(-7.25)), '2007': (103, np.float64(8.71)), '2008': (115, np.float64(118.86)), '2009': (112, np.float64(28.48)), '2010': (121, np.float64(-14.46)), '2011': (111, np.float64(-28.71)), '2012': (108, np.float64(-4.19)), '2013': (123, np.float64(23.97)), '2014': (108, np.float64(4.7)), '2015': (116, np.float64(-4.9)), '2016': (116, np.float64(-3.7)), '2017': (120, np.float64(24.3)), '2018': (108, np.float64(-1.55)), '2019': (106, np.float64(-6.98)), '2020': (119, np.float64(35.69)), '2021': (108, np.float64(23.07)), '2022': (105, np.float64(5.13)), '2023': (105, np.float64(1.15)), '2024': (106, np.float64(6.72)), '2025': (110, np.float64(-6.53)), '2026': (109, np.float64(-21.0))}
- {'2025-01': (10, np.float64(0.09)), '2025-02': (8, np.float64(1.56)), '2025-03': (8, np.float64(-10.93)), '2025-04': (5, np.float64(12.97)), '2025-05': (10, np.float64(-21.38)), '2025-06': (9, np.float64(5.75)), '2025-07': (13, np.float64(4.51)), '2025-08': (13, np.float64(3.23)), '2025-09': (10, np.float64(3.29)), '2025-10': (9, np.float64(0.43)), '2025-11': (6, np.float64(-4.84)), '2025-12': (9, np.float64(-1.23)), '2026-01': (8, np.float64(1.18)), '2026-02': (11, np.float64(4.62)), '2026-03': (8, np.float64(-3.25)), '2026-04': (12, np.float64(-8.16)), '2026-05': (10, np.float64(7.26)), '2026-06': (8, np.float64(-1.6)), '2026-07': (8, np.float64(-4.49)), '2026-08': (9, np.float64(-2.89)), '2026-09': (8, np.float64(-1.34)), '2026-10': (10, np.float64(1.03)), '2026-11': (10, np.float64(-10.03)), '2026-12': (7, np.float64(-3.35))}
- {'2026-11-30/2026-12-06': (3, np.float64(-2.87)), '2026-12-07/2026-12-13': (2, np.float64(2.66)), '2026-12-14/2026-12-20': (2, np.float64(-3.13))}

END OF ROUND

