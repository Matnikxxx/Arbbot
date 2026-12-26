# ROUND SIX portfolio

Round 6, pre-registered 2026-12-26 before any result. Aim: pass within six months and trade most weeks. The confirmed dip rule plus seven textbook components (short-term dips, turn of the month, Donchian breakouts) on US indices, gold, silver, oil and five currency pairs, daily bars, filled at the next open. A component joins if its dev net R > 0 and t >= 1.65. Equal risk per trade; the risk is the one with the most passes within 183 days on dev. Dev to 2012, test 2013 to 2026-12-24 read once. US index bars after 2012 were seen in earlier rounds under the dip rule. Cumulative trials 289. [Experimental]

| Market | First bar | Bars |
|---|---|---|
| SPY | 1993-01-29 00:00:00 | 8533 |
| QQQ | 1999-03-10 00:00:00 | 6991 |
| DIA | 1998-01-20 00:00:00 | 7277 |
| IWM | 2000-05-26 00:00:00 | 6683 |
| GLD | 2004-11-18 00:00:00 | 5558 |
| SLV | 2006-04-28 00:00:00 | 5196 |
| USO | 2006-04-10 00:00:00 | 5209 |
| EUR/USD | 2003-12-01 00:00:00 | 5984 |
| GBP/USD | 2003-12-01 00:00:00 | 5998 |
| USD/JPY | 1993-01-04 00:00:00 | 8856 |
| AUD/USD | 1993-01-04 00:00:00 | 8858 |
| USD/CAD | 1993-01-04 00:00:00 | 8856 |

| Component | Dev stats | Qualifies |
|---|---|---|
| us_dip10 | {'n': 630, 'win': 65.2, 'gross': 0.084, 'net': 0.063, 'total': 39.8, 't': 2.81} | True |
| us_dip25 | {'n': 1341, 'win': 63.0, 'gross': 0.042, 'net': 0.02, 'total': 27.4, 't': 1.28} | False |
| us_discount | {'n': 1708, 'win': 62.2, 'gross': 0.035, 'net': 0.014, 'total': 23.8, 't': 0.92} | False |
| us_turn_of_month | {'n': 707, 'win': 54.2, 'gross': 0.08, 'net': 0.052, 'total': 36.7, 't': 1.56} | False |
| macro_dip10 | {'n': 1062, 'win': 60.8, 'gross': 0.012, 'net': -0.007, 'total': -7.4, 't': -0.5} | False |
| macro_dip25 | {'n': 2139, 'win': 60.8, 'gross': 0.013, 'net': -0.006, 'total': -12.4, 't': -0.55} | False |
| macro_breakout20 | {'n': 779, 'win': 33.0, 'gross': 0.048, 'net': -0.034, 'total': -26.6, 't': -0.79} | False |
| macro_breakout55 | {'n': 366, 'win': 32.0, 'gross': 0.143, 'net': 0.01, 'total': 3.8, 't': 0.11} | False |

Portfolio: ['us_dip10']

| Component | Test stats (portfolio members only) |
|---|---|
| us_dip10 | {'n': 619, 'win': 68.3, 'gross': 0.084, 'net': 0.058, 'total': 35.8, 't': 2.12} |

dev: {'n': 630, 'win': 65.2, 'gross': 0.084, 'net': 0.063, 'total': 39.8, 't': 2.81}; Sharpe 0.46 (dip rule alone 0.46); weeks with a new trade 33%

test: {'n': 619, 'win': 68.3, 'gross': 0.084, 'net': 0.058, 'total': 35.8, 't': 2.12}; Sharpe 0.46 (dip rule alone 0.46); weeks with a new trade 41%

recent: {'n': 152, 'win': 69.7, 'gross': 0.1, 'net': 0.075, 'total': 11.4, 't': 1.44}; Sharpe 0.68 (dip rule alone 0.68); weeks with a new trade 43%

| Year | Trades | Total R |
|---|---|---|
| 2013 | 30 | 6.1 |
| 2014 | 45 | 1.7 |
| 2015 | 52 | 5.4 |
| 2016 | 37 | 2.1 |
| 2017 | 36 | 10.7 |
| 2018 | 43 | -0.6 |
| 2019 | 38 | -7.3 |
| 2020 | 47 | 1.3 |
| 2021 | 47 | 4.0 |
| 2022 | 48 | 2.3 |
| 2023 | 44 | -1.4 |
| 2024 | 51 | 6.8 |
| 2025 | 43 | 4.2 |
| 2026 | 58 | 0.4 |

| Rules | Risk % | Chosen on dev | Period | Starts | Pass in 6m | Fail in 6m | Still running | Median days | No edge | Dip alone | Pass in 3m | Pass in 12m | Fail in 12m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 0.25 |  | dev | 970 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 0.25 |  | test | 703 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 0.25 |  | recent | 129 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 0.5 |  | dev | 970 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 0.5 |  | test | 703 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 0.5 |  | recent | 129 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 0.75 |  | dev | 970 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 0.75 |  | test | 703 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 0.75 |  | recent | 129 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 1.0 |  | dev | 970 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 1.0 |  | test | 703 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 1.8 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 1.0 |  | recent | 129 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 1.5 |  | dev | 970 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.1 | 2.1 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 1.5 |  | test | 703 | 0.0 | 6.4 | 93.6 | None | 0.0 | 0.0 | 0.0 | 8.4 | 13.9 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 1.5 |  | recent | 129 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 21.4 | 0.0 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 2.0 |  | dev | 970 | 0.1 | 7.1 | 92.8 | 178.0 | 0.0 | 0.1 | 0.0 | 3.0 | 14.1 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 2.0 |  | test | 703 | 2.6 | 19.8 | 77.7 | 155.0 | 0.9 | 2.6 | 0.0 | 17.3 | 34.3 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 2.0 |  | recent | 129 | 10.1 | 7.0 | 82.9 | 151.0 | 0.8 | 10.1 | 0.0 | 34.0 | 13.6 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 2.5 | YES | dev | 970 | 3.2 | 18.1 | 78.8 | 156.0 | 0.5 | 3.2 | 0.0 | 9.3 | 26.6 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 2.5 | YES | test | 703 | 8.8 | 35.9 | 55.3 | 162.0 | 2.1 | 8.8 | 0.0 | 26.7 | 51.6 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 2.5 | YES | recent | 129 | 7.8 | 36.4 | 55.8 | 124.5 | 0.0 | 7.8 | 0.0 | 33.0 | 54.4 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 0.25 |  | dev | 970 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 0.25 |  | test | 703 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 0.25 |  | recent | 129 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 0.5 |  | dev | 970 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 0.5 |  | test | 703 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 0.5 |  | recent | 129 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 0.75 |  | dev | 970 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 0.75 |  | test | 703 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 0.75 |  | recent | 129 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 1.0 |  | dev | 970 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 1.0 |  | test | 703 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.1 | 1.8 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 1.0 |  | recent | 129 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 1.5 |  | dev | 970 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.1 | 2.1 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 1.5 |  | test | 703 | 1.0 | 6.4 | 92.6 | 171.0 | 0.0 | 1.0 | 0.0 | 6.5 | 13.6 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 1.5 |  | recent | 129 | 5.4 | 0.0 | 94.6 | 171.0 | 0.0 | 5.4 | 0.0 | 30.1 | 0.0 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 2.0 |  | dev | 970 | 0.1 | 7.5 | 92.5 | 154.0 | 0.1 | 0.1 | 0.0 | 4.0 | 13.0 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 2.0 |  | test | 703 | 2.1 | 20.3 | 77.5 | 148.0 | 0.9 | 2.1 | 0.0 | 8.9 | 35.1 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 2.0 |  | recent | 129 | 10.1 | 8.5 | 81.4 | 143.0 | 0.8 | 10.1 | 0.0 | 32.0 | 9.7 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 2.5 | YES | dev | 970 | 2.7 | 18.1 | 79.3 | 156.0 | 0.1 | 2.7 | 0.0 | 7.1 | 27.4 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 2.5 | YES | test | 703 | 1.8 | 37.0 | 61.2 | 157.0 | 0.1 | 1.8 | 0.0 | 8.3 | 55.8 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 2.5 | YES | recent | 129 | 3.1 | 36.4 | 60.5 | 129.5 | 0.0 | 3.1 | 0.0 | 4.9 | 52.4 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 0.25 |  | dev | 970 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 0.25 |  | test | 703 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 0.25 |  | recent | 129 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 0.5 |  | dev | 970 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 0.5 |  | test | 703 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 0.5 |  | recent | 129 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 0.75 |  | dev | 970 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 1.8 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 0.75 |  | test | 703 | 0.0 | 1.1 | 98.9 | None | 0.0 | 0.0 | 0.0 | 0.1 | 9.7 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 0.75 |  | recent | 129 | 0.0 | 0.0 | 100.0 | None | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 1.0 |  | dev | 970 | 0.0 | 2.1 | 97.9 | None | 0.0 | 0.0 | 0.0 | 0.1 | 8.1 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 1.0 |  | test | 703 | 0.1 | 16.2 | 83.6 | 155.0 | 0.0 | 0.1 | 0.0 | 8.6 | 32.8 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 1.0 |  | recent | 129 | 0.8 | 13.2 | 86.0 | 155.0 | 0.0 | 0.8 | 0.0 | 22.3 | 30.1 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 1.5 |  | dev | 970 | 2.2 | 23.1 | 74.7 | 162.0 | 0.1 | 2.2 | 0.0 | 7.0 | 33.2 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 1.5 |  | test | 703 | 4.8 | 45.1 | 50.1 | 155.0 | 0.4 | 4.8 | 0.0 | 21.1 | 63.0 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 1.5 |  | recent | 129 | 5.4 | 50.4 | 44.2 | 119.0 | 0.0 | 5.4 | 0.0 | 27.2 | 62.2 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 2.0 | YES | dev | 970 | 6.3 | 38.2 | 55.6 | 135.0 | 4.3 | 6.3 | 0.4 | 12.9 | 49.3 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 2.0 | YES | test | 703 | 6.3 | 72.8 | 20.9 | 135.5 | 1.6 | 6.3 | 1.4 | 9.2 | 86.4 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 2.0 | YES | recent | 129 | 19.4 | 74.5 | 6.2 | 113.0 | 4.7 | 19.4 | 5.6 | 26.2 | 73.7 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 2.5 |  | dev | 970 | 4.4 | 50.0 | 45.6 | 128.0 | 3.5 | 4.4 | 1.0 | 11.0 | 63.1 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 2.5 |  | test | 703 | 7.7 | 83.0 | 9.2 | 110.0 | 1.6 | 7.7 | 2.7 | 9.9 | 88.9 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 2.5 |  | recent | 129 | 14.7 | 82.9 | 2.3 | 114.0 | 0.8 | 14.7 | 3.5 | 20.4 | 79.6 |

ROUND SIX END
