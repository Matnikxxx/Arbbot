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
| 2010 | 31 | 45 | -1.8 |
| 2011 | 51 | 71 | 3.1 |
| 2012 | 55 | 67 | 4.8 |
| 2013 | 30 | 73 | 6.1 |
| 2014 | 45 | 64 | 1.7 |
| 2015 | 52 | 71 | 5.4 |
| 2016 | 37 | 70 | 2.1 |
| 2017 | 36 | 86 | 10.7 |
| 2018 | 43 | 65 | -0.6 |
| 2019 | 38 | 47 | -7.3 |
| 2020 | 47 | 66 | 1.3 |
| 2021 | 47 | 77 | 4.0 |
| 2022 | 48 | 69 | 2.3 |
| 2023 | 44 | 59 | -1.4 |
| 2024 | 51 | 76 | 6.8 |
| 2025 | 43 | 77 | 4.2 |
| 2026 | 56 | 61 | 0.6 |

| ETF | Period | Stats |
|---|---|---|
| DIA | dev | {'n': 118, 'win': 59.3, 'gross': 0.031, 'net': 0.006, 'total': 0.7, 't': 0.15} |
| IWM | dev | {'n': 111, 'win': 68.5, 'gross': 0.114, 'net': 0.097, 'total': 10.8, 't': 3.06} |
| QQQ | dev | {'n': 116, 'win': 58.6, 'gross': 0.028, 'net': 0.013, 'total': 1.5, 't': 0.35} |
| SPY | dev | {'n': 179, 'win': 69.3, 'gross': 0.129, 'net': 0.106, 'total': 18.9, 't': 3.38} |
| all | dev | {'n': 524, 'win': 64.5, 'gross': 0.081, 'net': 0.061, 'total': 31.9, 't': 2.61} |
| DIA | test | {'n': 189, 'win': 67.7, 'gross': 0.077, 'net': 0.046, 'total': 8.6, 't': 1.15} |
| IWM | test | {'n': 176, 'win': 68.2, 'gross': 0.092, 'net': 0.072, 'total': 12.7, 't': 2.12} |
| QQQ | test | {'n': 179, 'win': 67.6, 'gross': 0.069, 'net': 0.046, 'total': 8.3, 't': 1.11} |
| SPY | test | {'n': 179, 'win': 70.9, 'gross': 0.109, 'net': 0.08, 'total': 14.3, 't': 2.26} |
| all | test | {'n': 723, 'win': 68.6, 'gross': 0.086, 'net': 0.061, 'total': 43.9, 't': 2.39} |
| DIA | recent | {'n': 50, 'win': 66.0, 'gross': 0.094, 'net': 0.061, 'total': 3.0, 't': 0.83} |
| IWM | recent | {'n': 49, 'win': 69.4, 'gross': 0.085, 'net': 0.068, 'total': 3.3, 't': 1.11} |
| QQQ | recent | {'n': 48, 'win': 66.7, 'gross': 0.063, 'net': 0.042, 'total': 2.0, 't': 0.67} |
| SPY | recent | {'n': 47, 'win': 70.2, 'gross': 0.073, 'net': 0.04, 'total': 1.9, 't': 0.61} |
| all | recent | {'n': 194, 'win': 68.0, 'gross': 0.079, 'net': 0.053, 'total': 10.2, 't': 1.19} |

Same exposure, random timing (mean gross R of holding 3 sessions from every long-bias day): SPY 0.041, QQQ 0.039, DIA 0.027, IWM 0.019

| Rules | Risk % | Period | Starts | Pass % | Fail daily % | Fail max % | Unfinished % | Median calendar days | Pass % with no edge |
|---|---|---|---|---|---|---|---|---|---|
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 0.5 | dev | 886 | 22.5 | 0.0 | 0.0 | 77.5 | 5152.0 | 0.0 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 0.5 | test | 834 | 24.9 | 0.0 | 0.0 | 75.1 | 4103.5 | 0.0 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 0.5 | recent | 206 | 0.0 | 0.0 | 0.0 | 100.0 | None | 0.0 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 0.75 | dev | 886 | 49.4 | 0.0 | 0.0 | 50.6 | 3277.0 | 0.0 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 0.75 | test | 834 | 47.7 | 0.0 | 0.0 | 52.3 | 2126.5 | 0.0 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 0.75 | recent | 206 | 0.0 | 0.0 | 0.0 | 100.0 | None | 0.0 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 1.0 | dev | 886 | 66.3 | 0.0 | 4.4 | 29.3 | 2690.0 | 0.0 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 1.0 | test | 834 | 60.9 | 0.0 | 8.8 | 30.3 | 1405.0 | 4.8 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 1.0 | recent | 206 | 1.0 | 0.0 | 0.0 | 99.0 | 857.5 | 0.0 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 1.5 | dev | 886 | 67.6 | 0.0 | 15.8 | 16.6 | 1404.0 | 1.5 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 1.5 | test | 834 | 66.9 | 6.0 | 14.9 | 12.2 | 773.5 | 14.0 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 1.5 | recent | 206 | 50.5 | 0.0 | 0.0 | 49.5 | 722.0 | 3.9 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 2.0 | dev | 886 | 71.7 | 14.7 | 4.9 | 8.8 | 975.0 | 3.5 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 2.0 | test | 834 | 50.8 | 23.3 | 18.6 | 7.3 | 469.5 | 24.8 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 2.0 | recent | 206 | 53.9 | 0.0 | 16.5 | 29.6 | 473.0 | 28.2 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 2.5 | dev | 886 | 69.1 | 24.6 | 2.5 | 3.8 | 849.5 | 27.9 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 2.5 | test | 834 | 39.1 | 37.9 | 16.9 | 6.1 | 326.0 | 15.3 |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 2.5 | recent | 206 | 31.1 | 22.8 | 21.4 | 24.8 | 330.5 | 1.9 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 0.5 | dev | 886 | 27.4 | 0.0 | 0.0 | 72.6 | 4607.0 | 0.0 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 0.5 | test | 834 | 33.3 | 0.0 | 0.0 | 66.7 | 3437.5 | 0.0 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 0.5 | recent | 206 | 0.0 | 0.0 | 0.0 | 100.0 | None | 0.0 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 0.75 | dev | 886 | 60.6 | 0.0 | 0.0 | 39.4 | 2989.0 | 0.0 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 0.75 | test | 834 | 56.6 | 0.0 | 0.0 | 43.4 | 1815.5 | 0.0 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 0.75 | recent | 206 | 0.0 | 0.0 | 0.0 | 100.0 | None | 0.0 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 1.0 | dev | 886 | 70.3 | 0.0 | 2.0 | 27.7 | 2299.0 | 0.0 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 1.0 | test | 834 | 74.6 | 0.0 | 6.2 | 19.2 | 1255.0 | 1.7 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 1.0 | recent | 206 | 25.2 | 0.0 | 0.0 | 74.8 | 805.5 | 0.0 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 1.5 | dev | 886 | 72.3 | 0.0 | 10.5 | 17.2 | 1281.0 | 0.0 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 1.5 | test | 834 | 65.7 | 6.1 | 18.1 | 10.1 | 801.5 | 12.9 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 1.5 | recent | 206 | 59.2 | 0.0 | 0.0 | 40.8 | 678.5 | 8.3 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 2.0 | dev | 886 | 68.5 | 12.4 | 4.6 | 14.4 | 926.0 | 7.2 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 2.0 | test | 834 | 47.6 | 25.5 | 18.9 | 7.9 | 645.0 | 6.6 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 2.0 | recent | 206 | 58.3 | 0.0 | 9.7 | 32.0 | 605.5 | 14.1 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 2.5 | dev | 886 | 67.3 | 26.4 | 2.4 | 4.0 | 885.5 | 14.8 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 2.5 | test | 834 | 19.5 | 52.9 | 21.2 | 6.4 | 443.0 | 2.3 |
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 2.5 | recent | 206 | 3.4 | 48.5 | 22.3 | 25.7 | 140.0 | 0.0 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 0.5 | dev | 886 | 54.2 | 0.0 | 0.0 | 45.8 | 3213.0 | 0.0 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 0.5 | test | 834 | 43.3 | 0.0 | 13.3 | 43.4 | 1977.0 | 0.0 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 0.5 | recent | 206 | 0.0 | 0.0 | 0.0 | 100.0 | None | 0.0 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 0.75 | dev | 886 | 64.7 | 0.0 | 12.0 | 23.4 | 2114.0 | 0.0 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 0.75 | test | 834 | 58.3 | 0.0 | 23.1 | 18.6 | 1064.5 | 10.7 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 0.75 | recent | 206 | 26.2 | 0.0 | 0.0 | 73.8 | 798.5 | 0.0 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 1.0 | dev | 886 | 68.6 | 0.0 | 14.8 | 16.6 | 1276.0 | 2.0 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 1.0 | test | 834 | 54.9 | 9.8 | 26.6 | 8.6 | 675.0 | 13.1 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 1.0 | recent | 206 | 42.7 | 0.0 | 22.3 | 35.0 | 698.5 | 2.4 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 1.5 | dev | 886 | 68.2 | 23.1 | 6.4 | 2.3 | 905.0 | 7.9 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 1.5 | test | 834 | 29.1 | 34.5 | 30.9 | 5.4 | 323.0 | 11.6 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 1.5 | recent | 206 | 21.4 | 19.4 | 37.4 | 21.8 | 326.0 | 0.5 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 2.0 | dev | 886 | 43.0 | 51.6 | 5.4 | 0.0 | 506.0 | 12.4 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 2.0 | test | 834 | 12.1 | 65.5 | 20.6 | 1.8 | 186.0 | 3.4 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 2.0 | recent | 206 | 14.6 | 33.0 | 45.1 | 7.3 | 137.5 | 8.3 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 2.5 | dev | 886 | 27.0 | 55.0 | 18.1 | 0.0 | 413.0 | 15.0 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 2.5 | test | 834 | 9.8 | 81.7 | 7.3 | 1.2 | 139.5 | 2.4 |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 2.5 | recent | 206 | 10.7 | 84.0 | 0.5 | 4.9 | 124.5 | 2.9 |
