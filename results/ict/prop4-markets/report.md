# Frozen swing rule on new markets

Round 4, pre-registered 2026-12-26 before any result. One rule, rsi2_both_3.0atr, frozen as chosen in round 3 (where it missed its holdout bar: t 1.57 against 1.65). Two tests on data not used before: (A) CAC 40, Euro Stoxx 50, ASX 200 and Hang Seng, 2010-11 to 2026-11; (B) SPY, QQQ, DIA and IWM daily bars from inception to 2010-11-12, filled at the next day's open. Each is confirmed if pooled net R > 0 and t >= 1.65. If B is confirmed the rule may be kept for the US indices only; other markets need A. Cumulative trials 281. [Experimental] Amended before results: HistData has no Euro Stoxx 50 files after 2019, so that market ends there.

| Market | Sessions | First | Last | Stats |
|---|---|---|---|---|
| FRXEUR | 3943 | 2010-11-15 | 2026-11-13 | {'n': 163, 'win': 60.7, 'gross': 0.024, 'net': -0.0, 'total': -0.1, 't': -0.01} |
| ETXEUR | 1150 | 2010-11-15 | 2019-02-01 | {'n': 45, 'win': 57.8, 'gross': 0.082, 'net': 0.059, 'total': 2.6, 't': 0.83} |
| AUXAUD | 3302 | 2010-11-22 | 2026-11-13 | {'n': 141, 'win': 68.1, 'gross': 0.057, 'net': 0.027, 'total': 3.8, 't': 0.67} |
| HKXHKD | 3327 | 2011-03-16 | 2026-11-13 | {'n': 152, 'win': 63.2, 'gross': 0.023, 'net': -0.002, 'total': -0.4, 't': -0.06} |

Pooled: {'n': 501, 'win': 63.3, 'gross': 0.038, 'net': 0.012, 'total': 6.0, 't': 0.53}
Confirmed: False
