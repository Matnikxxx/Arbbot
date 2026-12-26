# Round 9: the US dip rule on faster bars

Pre-registered 2026-12-26 before its results. Card 23's dip rule (RSI(2) under 10, or 5; 200-session trend; stop 3 ATR; exit above the previous bar's high; at most 10 bars) on 65, 130 and 195 minute cash-session bars of US100 and US500. Stops are checked on every minute, overnight included. Joins if on dev net R > 0, t >= 2 and both markets are positive. Dev 2011-2018; test 2019 to 2026-11 read once, only for the chosen one. Cumulative trials 332. [Experimental]

| Market | First | Last | Bars |
|---|---|---|---|
| NSXUSD | 2010-11-14 | 2026-11-13 | 5333500 |
| SPXUSD | 2010-11-14 | 2026-11-13 | 4698611 |

| Component | Dev stats | Markets positive |
|---|---|---|
| dip_65m_rsi2_10 | {'n': 1170, 'win': 60.6, 'gross': 0.007, 'net': -0.035, 'total': -41.2, 't': -1.71} | 0/2 |
| dip_65m_rsi2_5_10 | {'n': 693, 'win': 59.5, 'gross': -0.013, 'net': -0.053, 'total': -36.8, 't': -2.0} | 0/2 |
| dip_130m_rsi2_10 | {'n': 567, 'win': 63.7, 'gross': 0.009, 'net': -0.026, 'total': -14.8, 't': -0.97} | 0/2 |
| dip_130m_rsi2_5_10 | {'n': 302, 'win': 66.6, 'gross': 0.041, 'net': 0.005, 'total': 1.5, 't': 0.14} | 1/2 |
| dip_195m_rsi2_10 | {'n': 358, 'win': 65.6, 'gross': 0.053, 'net': 0.019, 'total': 6.7, 't': 0.57} | 2/2 |
| dip_195m_rsi2_5_10 | {'n': 187, 'win': 69.5, 'gross': 0.102, 'net': 0.068, 'total': 12.8, 't': 1.56} | 2/2 |

Portfolio: []

END OF ROUND
