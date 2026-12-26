# Frozen swing rule on US index ETF daily bars, first available day to 2010-11-12

Round 4, pre-registered 2026-12-26 before any result. One rule, rsi2_both_3.0atr, frozen as chosen in round 3 (where it missed its holdout bar: t 1.57 against 1.65). Two tests on data not used before: (A) CAC 40, Euro Stoxx 50, ASX 200 and Hang Seng, 2010-11 to 2026-11; (B) SPY, QQQ, DIA and IWM daily bars from inception to 2010-11-12, filled at the next day's open. Each is confirmed if pooled net R > 0 and t >= 1.65. If B is confirmed the rule may be kept for the US indices only; other markets need A. Cumulative trials 281. [Experimental]

| ETF | First bar | Bars | Stats |
|---|---|---|---|
| SPY | 1993-01-29 00:00:00 | 4482 | {'n': 178, 'win': 69.7, 'gross': 0.13, 'net': 0.107, 'total': 19.0, 't': 3.41} |
| QQQ | 1999-03-10 00:00:00 | 2940 | {'n': 115, 'win': 59.1, 'gross': 0.03, 'net': 0.015, 'total': 1.7, 't': 0.4} |
| DIA | 1998-01-20 00:00:00 | 3226 | {'n': 117, 'win': 59.8, 'gross': 0.033, 'net': 0.008, 'total': 0.9, 't': 0.18} |
| IWM | 2000-05-26 00:00:00 | 2632 | {'n': 109, 'win': 67.9, 'gross': 0.109, 'net': 0.093, 'total': 10.1, 't': 2.88} |

Pooled: {'n': 519, 'win': 64.7, 'gross': 0.082, 'net': 0.061, 'total': 31.7, 't': 2.6}
Confirmed: True

| Year | Trades | Win% | Total R |
|---|---|---|---|
| 1993 | 3 | 100 | 0.8 |
| 1994 | 10 | 60 | -0.3 |
| 1995 | 6 | 100 | 2.4 |
| 1996 | 13 | 69 | 0.2 |
| 1997 | 14 | 86 | 4.0 |
| 1998 | 13 | 77 | 2.2 |
| 1999 | 25 | 68 | 1.8 |
| 2000 | 27 | 67 | 1.6 |
| 2001 | 40 | 57 | -0.0 |
| 2002 | 37 | 57 | 2.5 |
| 2003 | 42 | 79 | 6.9 |
| 2004 | 42 | 57 | -1.5 |
| 2005 | 47 | 51 | -2.4 |
| 2006 | 44 | 73 | 6.5 |
| 2007 | 41 | 54 | -1.2 |
| 2008 | 37 | 70 | 4.8 |
| 2009 | 52 | 73 | 5.5 |
| 2010 | 26 | 46 | -2.0 |
