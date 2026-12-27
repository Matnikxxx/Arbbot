# MOMENTUM

Round 18, pre-registered 2026-12-27. Changed after seeing round 17's 2011-2018 numbers: the four noise-band rules made money before costs on US100, but a fixed 1.5-point spread is 0.03 to 0.1% of the old prices and under 0.01% today. So 2011-2018 is charged 0.01% a round trip, and 2019 onward the real point cost (1.5 points plus half for slippage). Qualify: t >= 2 on 2011-2018. If several do, the one trading in the most weeks is the candidate. Pass: t >= 1.65 on US100 from 2019, which has not been read for these rules. US500 is a cross-check only. 2026 is checked last. Cumulative trials 485. [Experimental]

| Rule | Set | Dev summary | Before costs, average % | Weeks with a trade % | Markets ahead |
|---|---|---|---|---|---|
| noise1.0 | us100 | {'trades': 1836, 'win_pct': 37.4, 'avg_trade_pct': 0.029, 'avg_win_pct': 0.42, 'avg_loss_pct': -0.21, 'worst_pct': -2.3, 't': 2.84} | 0.039 | 98.0 | 1/1 |
| noise1.0_long | us100 | {'trades': 949, 'win_pct': 39.6, 'avg_trade_pct': 0.03, 'avg_win_pct': 0.34, 'avg_loss_pct': -0.18, 'worst_pct': -1.1, 't': 2.55} | 0.040 | 85.0 | 1/1 |
| noise1.5 | us100 | {'trades': 1125, 'win_pct': 40.5, 'avg_trade_pct': 0.036, 'avg_win_pct': 0.41, 'avg_loss_pct': -0.22, 'worst_pct': -1.7, 't': 2.69} | 0.046 | 85.0 | 1/1 |
| noise1.5_long | us100 | {'trades': 530, 'win_pct': 46.4, 'avg_trade_pct': 0.047, 'avg_win_pct': 0.31, 'avg_loss_pct': -0.18, 'worst_pct': -1.1, 't': 2.96} | 0.057 | 64.0 | 1/1 |
| noise1.0 | us500_check | {'trades': 1131, 'win_pct': 35.5, 'avg_trade_pct': 0.009, 'avg_win_pct': 0.41, 'avg_loss_pct': -0.21, 'worst_pct': -1.9, 't': 0.79} | 0.019 | 68.0 | 1/1 |
| noise1.0_long | us500_check | {'trades': 532, 'win_pct': 35.9, 'avg_trade_pct': -0.001, 'avg_win_pct': 0.32, 'avg_loss_pct': -0.18, 'worst_pct': -1.1, 't': -0.1} | 0.009 | 52.0 | 0/1 |
| noise1.5 | us500_check | {'trades': 661, 'win_pct': 38.7, 'avg_trade_pct': 0.011, 'avg_win_pct': 0.39, 'avg_loss_pct': -0.23, 'worst_pct': -1.9, 't': 0.72} | 0.021 | 58.0 | 1/1 |
| noise1.5_long | us500_check | {'trades': 287, 'win_pct': 39.0, 'avg_trade_pct': -0.007, 'avg_win_pct': 0.31, 'avg_loss_pct': -0.21, 'worst_pct': -1.1, 't': -0.33} | 0.003 | 37.0 | 0/1 |

Qualified on dev: [('us100', 'noise1.0'), ('us100', 'noise1.0_long'), ('us100', 'noise1.5'), ('us100', 'noise1.5_long')]

## us100: noise1.0

- dev: {'trades': 1836, 'win_pct': 37.4, 'avg_trade_pct': 0.029, 'avg_win_pct': 0.42, 'avg_loss_pct': -0.21, 'worst_pct': -2.3, 't': 2.84}, weeks 98.0%, sum 52.5%, before costs 70.9%
- test: {'trades': 1690, 'win_pct': 39.3, 'avg_trade_pct': 0.021, 'avg_win_pct': 0.5, 'avg_loss_pct': -0.29, 'worst_pct': -2.6, 't': 1.51}, weeks 91.0%, sum 34.9%, before costs 63.0%
- y2026: {'trades': 205, 'win_pct': 38.0, 'avg_trade_pct': 0.032, 'avg_win_pct': 0.49, 'avg_loss_pct': -0.25, 'worst_pct': -1.1, 't': 1.02}, weeks 85.0%, sum 6.5%, before costs 8.2%
- {'2011': (239, np.float64(5.9)), '2012': (227, np.float64(12.0)), '2013': (225, np.float64(-0.4)), '2014': (235, np.float64(5.8)), '2015': (227, np.float64(0.8)), '2016': (237, np.float64(-0.5)), '2017': (218, np.float64(3.0)), '2018': (228, np.float64(25.9)), '2019': (218, np.float64(-3.1)), '2020': (225, np.float64(-8.3)), '2021': (222, np.float64(6.8)), '2022': (261, np.float64(14.4)), '2023': (118, np.float64(3.6)), '2024': (225, np.float64(6.9)), '2025': (216, np.float64(8.2)), '2026': (205, np.float64(6.5))}
- {'2026-01': (24, np.float64(-3.7)), '2026-02': (23, np.float64(1.2)), '2026-03': (18, np.float64(2.4)), '2026-04': (13, np.float64(0.2)), '2026-05': (28, np.float64(-1.1)), '2026-06': (20, np.float64(1.5)), '2026-07': (21, np.float64(-0.9)), '2026-08': (9, np.float64(1.8)), '2026-09': (16, np.float64(0.9)), '2026-10': (19, np.float64(2.2)), '2026-11': (14, np.float64(2.0))}

## us100: noise1.0_long

- dev: {'trades': 949, 'win_pct': 39.6, 'avg_trade_pct': 0.03, 'avg_win_pct': 0.34, 'avg_loss_pct': -0.18, 'worst_pct': -1.1, 't': 2.55}, weeks 85.0%, sum 28.3%, before costs 37.8%
- test: {'trades': 859, 'win_pct': 43.3, 'avg_trade_pct': 0.041, 'avg_win_pct': 0.44, 'avg_loss_pct': -0.26, 'worst_pct': -1.7, 't': 2.37}, weeks 80.0%, sum 35.5%, before costs 49.8%
- y2026: {'trades': 110, 'win_pct': 37.3, 'avg_trade_pct': 0.002, 'avg_win_pct': 0.42, 'avg_loss_pct': -0.24, 'worst_pct': -1.1, 't': 0.04}, weeks 73.0%, sum 0.2%, before costs 1.1%
- {'2011': (114, np.float64(6.4)), '2012': (122, np.float64(7.3)), '2013': (127, np.float64(-0.1)), '2014': (121, np.float64(2.4)), '2015': (99, np.float64(2.7)), '2016': (117, np.float64(3.5)), '2017': (122, np.float64(2.2)), '2018': (127, np.float64(3.9)), '2019': (115, np.float64(3.2)), '2020': (125, np.float64(-0.1)), '2021': (117, np.float64(7.2)), '2022': (113, np.float64(14.2)), '2023': (65, np.float64(2.4)), '2024': (111, np.float64(1.5)), '2025': (103, np.float64(7.0)), '2026': (110, np.float64(0.2))}
- {'2026-01': (11, np.float64(-1.3)), '2026-02': (11, np.float64(-0.6)), '2026-03': (7, np.float64(0.7)), '2026-04': (9, np.float64(1.0)), '2026-05': (22, np.float64(-0.2)), '2026-06': (11, np.float64(0.1)), '2026-07': (5, np.float64(-0.8)), '2026-08': (6, np.float64(2.2)), '2026-09': (9, np.float64(1.5)), '2026-10': (11, np.float64(-0.7)), '2026-11': (8, np.float64(-1.7))}

## us100: noise1.5

- dev: {'trades': 1125, 'win_pct': 40.5, 'avg_trade_pct': 0.036, 'avg_win_pct': 0.41, 'avg_loss_pct': -0.22, 'worst_pct': -1.7, 't': 2.69}, weeks 85.0%, sum 40.0%, before costs 51.2%
- test: {'trades': 1057, 'win_pct': 39.5, 'avg_trade_pct': 0.013, 'avg_win_pct': 0.46, 'avg_loss_pct': -0.28, 'worst_pct': -2.7, 't': 0.73}, weeks 81.0%, sum 13.6%, before costs 30.9%
- y2026: {'trades': 131, 'win_pct': 34.4, 'avg_trade_pct': 0.004, 'avg_win_pct': 0.48, 'avg_loss_pct': -0.25, 'worst_pct': -1.0, 't': 0.11}, weeks 83.0%, sum 0.6%, before costs 1.6%
- {'2011': (148, np.float64(-1.0)), '2012': (136, np.float64(5.2)), '2013': (134, np.float64(1.6)), '2014': (135, np.float64(7.7)), '2015': (148, np.float64(4.4)), '2016': (155, np.float64(3.1)), '2017': (127, np.float64(3.3)), '2018': (142, np.float64(15.6)), '2019': (130, np.float64(-1.2)), '2020': (128, np.float64(-6.2)), '2021': (141, np.float64(4.6)), '2022': (158, np.float64(10.2)), '2023': (83, np.float64(-4.7)), '2024': (156, np.float64(7.8)), '2025': (130, np.float64(2.6)), '2026': (131, np.float64(0.6))}
- {'2026-01': (13, np.float64(-1.6)), '2026-02': (14, np.float64(-0.5)), '2026-03': (11, np.float64(1.7)), '2026-04': (8, np.float64(-0.5)), '2026-05': (21, np.float64(-2.4)), '2026-06': (10, np.float64(2.0)), '2026-07': (13, np.float64(-2.0)), '2026-08': (5, np.float64(1.3)), '2026-09': (15, np.float64(-0.0)), '2026-10': (13, np.float64(0.6)), '2026-11': (8, np.float64(2.0))}

## us100: noise1.5_long

- dev: {'trades': 530, 'win_pct': 46.4, 'avg_trade_pct': 0.047, 'avg_win_pct': 0.31, 'avg_loss_pct': -0.18, 'worst_pct': -1.1, 't': 2.96}, weeks 64.0%, sum 25.0%, before costs 30.3%
- test: {'trades': 504, 'win_pct': 43.7, 'avg_trade_pct': 0.031, 'avg_win_pct': 0.37, 'avg_loss_pct': -0.23, 'worst_pct': -1.6, 't': 1.43}, weeks 62.0%, sum 15.5%, before costs 23.8%
- y2026: {'trades': 62, 'win_pct': 35.5, 'avg_trade_pct': 0.015, 'avg_win_pct': 0.44, 'avg_loss_pct': -0.22, 'worst_pct': -0.7, 't': 0.25}, weeks 54.0%, sum 0.9%, before costs 1.4%
- {'2011': (65, np.float64(5.4)), '2012': (60, np.float64(6.6)), '2013': (72, np.float64(-0.4)), '2014': (63, np.float64(1.5)), '2015': (64, np.float64(3.2)), '2016': (78, np.float64(3.6)), '2017': (64, np.float64(1.4)), '2018': (64, np.float64(3.5)), '2019': (62, np.float64(3.9)), '2020': (69, np.float64(-0.1)), '2021': (63, np.float64(5.3)), '2022': (65, np.float64(5.2)), '2023': (48, np.float64(-2.8)), '2024': (84, np.float64(0.2)), '2025': (51, np.float64(2.9)), '2026': (62, np.float64(0.9))}
- {'2026-01': (5, np.float64(-0.2)), '2026-02': (4, np.float64(-0.4)), '2026-03': (5, np.float64(0.8)), '2026-04': (6, np.float64(-0.1)), '2026-05': (16, np.float64(-1.2)), '2026-06': (4, np.float64(1.3)), '2026-07': (3, np.float64(-0.1)), '2026-08': (3, np.float64(1.6)), '2026-09': (6, np.float64(1.0)), '2026-10': (5, np.float64(-0.6)), '2026-11': (5, np.float64(-1.3))}

END OF ROUND
