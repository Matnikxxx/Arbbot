# Round 7: fast forex and index models

Pre-registered 2026-12-26 before any result. Aim: pass quickly and trade most weeks on forex and indices. 13 new components (night reversion, London breakout, index overnight hold, daily reversion on forex) plus the known dip rule. HistData one-minute bars; forex spreads are FXCM medians by New York half hour, index spreads assumed. One component per family joins if on dev its net R > 0, t >= 2 and most of its markets are positive. Risk: most passes within 183 days on dev. Dev 2011-2018; test 2019 to 2026-11 read once. If a forex component joins, it is then re-run unchanged on FXCM real bid and ask bars. Cumulative trials 302. [Experimental] Amended before any result: an assumed forex commission of 0.005% of the position a round trip (about half a pip) is added to the spread, because the FXCM spreads are thinner than a typical prop account's total cost.

| Market | First | Last | Bars |
|---|---|---|---|
| NSXUSD | 2010-11-14 | 2026-11-13 | 5333500 |
| SPXUSD | 2010-11-14 | 2026-11-13 | 4698611 |
| EURGBP | 2010-01-03 | 2026-11-13 | 6133966 |
| EURCHF | 2010-01-03 | 2026-11-13 | 6081356 |
| AUDNZD | 2010-01-03 | 2026-11-13 | 6210677 |
| AUDCAD | 2010-01-03 | 2026-11-13 | 6205595 |
| NZDCAD | 2010-01-03 | 2026-11-13 | 6164842 |
| GBPCHF | 2010-01-03 | 2026-11-13 | 6202201 |
| EURUSD | 2010-01-03 | 2026-11-13 | 6186531 |
| USDCHF | 2010-01-03 | 2026-11-13 | 6133997 |
| USDCAD | 2010-01-03 | 2026-11-13 | 6083682 |

| Component | Dev stats | Markets positive |
|---|---|---|
| night_z2.0_s2.0 | {'n': 26937, 'win': 50.0, 'gross': 0.097, 'net': -0.109, 'total': -2928.0, 't': -12.48} | 0/9 |
| night_z2.0_s4.0 | {'n': 22337, 'win': 58.9, 'gross': 0.061, 'net': -0.03, 'total': -664.8, 't': -5.25} | 1/9 |
| night_z2.5_s2.0 | {'n': 11995, 'win': 47.7, 'gross': 0.097, 'net': -0.108, 'total': -1293.8, 't': -7.84} | 0/9 |
| night_z2.5_s4.0 | {'n': 10594, 'win': 56.5, 'gross': 0.064, 'net': -0.025, 'total': -263.4, 't': -2.9} | 0/9 |
| night_z3.0_s2.0 | {'n': 3826, 'win': 45.0, 'gross': 0.071, 'net': -0.119, 'total': -455.2, 't': -4.94} | 0/9 |
| night_z3.0_s4.0 | {'n': 3554, 'win': 52.8, 'gross': 0.048, 'net': -0.032, 'total': -114.4, 't': -2.18} | 3/9 |
| breakout_1r | {'n': 14390, 'win': 49.3, 'gross': 0.004, 'net': -0.053, 'total': -769.0, 't': -5.82} | 0/9 |
| breakout_noon | {'n': 14390, 'win': 42.0, 'gross': 0.006, 'net': -0.053, 'total': -764.1, 't': -4.0} | 0/9 |
| overnight_all | {'n': 3458, 'win': 50.1, 'gross': 0.026, 'net': -0.028, 'total': -97.0, 't': -2.7} | 0/2 |
| overnight_trend | {'n': 3018, 'win': 50.0, 'gross': 0.024, 'net': -0.032, 'total': -97.6, 't': -3.0} | 0/2 |
| overnight_dip | {'n': 1324, 'win': 52.8, 'gross': 0.041, 'net': -0.016, 'total': -20.7, 't': -0.92} | 0/2 |
| fx_dip10 | {'n': 2078, 'win': 60.7, 'gross': 0.006, 'net': -0.019, 'total': -39.7, 't': -1.6} | 4/9 |
| fx_dip25 | {'n': 3745, 'win': 60.8, 'gross': 0.004, 'net': -0.022, 'total': -81.9, 't': -2.41} | 1/9 |
| us_dip10 | {'n': 158, 'win': 70.9, 'gross': 0.12, 'net': 0.089, 'total': 14.1, 't': 1.86} | 2/2 |

Portfolio: []

END OF ROUND
