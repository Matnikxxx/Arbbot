# Frozen swing rule on US index ETF daily bars, first available day to 2026-12-24

Round 5, pre-registered 2026-12-26 before its results. The confirmed rule, unchanged, on four US index markets (ETF daily bars stand in for US500, US100, US30, US2000), filled at the next open. Risk per trade is chosen on 1993-2010 only, per rule set: the highest pass share. 2011-2026 is then read at that risk. SPY and QQQ after 2010 overlap data read in round 3; DIA and IWM after 2010 are new. [Experimental]

| ETF | First bar | Bars | Stats |
|---|---|---|---|
| SPY | 1993-01-29 00:00:00 | 8533 | {'n': 358, 'win': 70.1, 'gross': 0.119, 'net': 0.093, 'total': 33.2, 't': 3.93} |
| QQQ | 1999-03-10 00:00:00 | 6991 | {'n': 295, 'win': 64.1, 'gross': 0.053, 'net': 0.033, 'total': 9.8, 't': 1.14} |
| DIA | 1998-01-20 00:00:00 | 7277 | {'n': 307, 'win': 64.5, 'gross': 0.06, 'net': 0.03, 'total': 9.3, 't': 1.04} |
| IWM | 2000-05-26 00:00:00 | 6683 | {'n': 287, 'win': 68.3, 'gross': 0.1, 'net': 0.082, 'total': 23.5, 't': 3.39} |

Pooled: {'n': 1247, 'win': 66.9, 'gross': 0.084, 'net': 0.061, 'total': 75.8, 't': 3.44}
Confirmed: True

| Year | Trades | Win% | Total R |
|---|---|---|---|
| 1993 | 3 | 100 | 0.8 |
| 1994 | 10 | 60 | -0.3 |
