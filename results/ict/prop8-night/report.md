# Round 8: night reversion, large stretches only

Pre-registered 2026-12-26 before its results. Round 7 found night reversion positive before costs (+0.06 to +0.10R, 2011-2018) and negative after them. 24 variants that trade only when the way back to the mean is worth 6, 10 or 15 times the full round-trip cost, from 19:00 New York, on forex and on US100/US500. Data after 2018 are not loaded; the 2019-2026 test is unread for this family. Bar raised to t >= 3 because the idea came from the same dev data. Same costs as round 7. Cumulative trials 326. [Experimental]

| Market | First | Last | Bars |
|---|---|---|---|
| NSXUSD | 2010-11-14 | 2018-12-31 | 2687073 |
| SPXUSD | 2010-11-14 | 2018-12-31 | 2117667 |
| EURGBP | 2010-01-03 | 2018-12-31 | 3259727 |
| EURCHF | 2010-01-03 | 2018-12-31 | 3212681 |
| AUDNZD | 2010-01-03 | 2018-12-31 | 3335542 |
| AUDCAD | 2010-01-03 | 2018-12-31 | 3326380 |
| NZDCAD | 2010-01-03 | 2018-12-31 | 3292682 |
| GBPCHF | 2010-01-03 | 2018-12-31 | 3333041 |
| EURUSD | 2010-01-03 | 2018-12-31 | 3309069 |
| USDCHF | 2010-01-03 | 2018-12-31 | 3271308 |
| USDCAD | 2010-01-03 | 2018-12-31 | 3210830 |

| Component | Dev stats | Markets positive |
|---|---|---|
| fx_night15_z2.0_edge6 | {'n': 16868, 'win': 56.9, 'gross': 0.052, 'net': -0.019, 'total': -316.1, 't': -2.97} | 3/9 |
| fx_night15_z2.0_edge10 | {'n': 10729, 'win': 55.0, 'gross': 0.047, 'net': -0.005, 'total': -48.4, 't': -0.61} | 4/9 |
| fx_night15_z2.0_edge15 | {'n': 5832, 'win': 54.6, 'gross': 0.044, 'net': 0.007, 'total': 38.3, 't': 0.72} | 5/9 |
| fx_night15_z2.5_edge6 | {'n': 8659, 'win': 55.1, 'gross': 0.053, 'net': -0.02, 'total': -172.9, 't': -2.16} | 5/9 |
| fx_night15_z2.5_edge10 | {'n': 6189, 'win': 54.2, 'gross': 0.053, 'net': -0.001, 'total': -6.1, 't': -0.1} | 4/9 |
| fx_night15_z2.5_edge15 | {'n': 3693, 'win': 53.2, 'gross': 0.038, 'net': -0.002, 'total': -7.4, 't': -0.17} | 5/9 |
| fx_night30_z2.0_edge6 | {'n': 8972, 'win': 53.7, 'gross': 0.036, 'net': -0.013, 'total': -120.5, 't': -2.04} | 5/9 |
| fx_night30_z2.0_edge10 | {'n': 7280, 'win': 53.2, 'gross': 0.035, 'net': -0.006, 'total': -42.6, 't': -0.83} | 4/9 |
| fx_night30_z2.0_edge15 | {'n': 4945, 'win': 54.1, 'gross': 0.037, 'net': 0.006, 'total': 28.3, 't': 0.73} | 5/9 |
| fx_night30_z2.5_edge6 | {'n': 3994, 'win': 53.5, 'gross': 0.039, 'net': -0.01, 'total': -39.4, 't': -1.03} | 4/9 |
| fx_night30_z2.5_edge10 | {'n': 3552, 'win': 53.7, 'gross': 0.038, 'net': -0.004, 'total': -15.0, 't': -0.42} | 4/9 |
| fx_night30_z2.5_edge15 | {'n': 2677, 'win': 53.8, 'gross': 0.029, 'net': -0.005, 'total': -13.3, 't': -0.45} | 5/9 |
| us_night15_z2.0_edge6 | {'n': 1118, 'win': 47.0, 'gross': 0.003, 'net': -0.074, 'total': -82.9, 't': -3.94} | 0/2 |
| us_night15_z2.0_edge10 | {'n': 531, 'win': 48.8, 'gross': -0.004, 'net': -0.055, 'total': -28.9, 't': -2.0} | 0/2 |
| us_night15_z2.0_edge15 | {'n': 268, 'win': 49.6, 'gross': -0.024, 'net': -0.06, 'total': -16.1, 't': -1.67} | 0/2 |
| us_night15_z2.5_edge6 | {'n': 575, 'win': 44.3, 'gross': -0.021, 'net': -0.107, 'total': -61.7, 't': -3.88} | 0/2 |
| us_night15_z2.5_edge10 | {'n': 293, 'win': 47.1, 'gross': -0.024, 'net': -0.08, 'total': -23.6, 't': -2.17} | 0/2 |
| us_night15_z2.5_edge15 | {'n': 155, 'win': 46.5, 'gross': -0.053, 'net': -0.094, 'total': -14.6, 't': -2.0} | 0/2 |
| us_night30_z2.0_edge6 | {'n': 595, 'win': 47.2, 'gross': 0.037, 'net': -0.015, 'total': -8.9, 't': -0.96} | 0/2 |
| us_night30_z2.0_edge10 | {'n': 400, 'win': 46.0, 'gross': 0.009, 'net': -0.028, 'total': -11.1, 't': -1.51} | 0/2 |
| us_night30_z2.0_edge15 | {'n': 242, 'win': 47.5, 'gross': -0.012, 'net': -0.039, 'total': -9.3, 't': -1.57} | 0/2 |
| us_night30_z2.5_edge6 | {'n': 213, 'win': 53.1, 'gross': 0.054, 'net': -0.001, 'total': -0.3, 't': -0.05} | 1/2 |
| us_night30_z2.5_edge10 | {'n': 152, 'win': 52.0, 'gross': 0.025, 'net': -0.014, 'total': -2.2, 't': -0.42} | 1/2 |
| us_night30_z2.5_edge15 | {'n': 107, 'win': 50.5, 'gross': -0.014, 'net': -0.044, 'total': -4.7, 't': -1.1} | 0/2 |

Portfolio: []

END OF ROUND
