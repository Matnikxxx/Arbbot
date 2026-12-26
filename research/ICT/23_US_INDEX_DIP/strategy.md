# 23. US Index Dip (prop-challenge candidate) [Experimental]

2026-12-26. Buy a sharp two-day dip while the index is in a long-term uptrend; mirror it for shorts in a downtrend.
Real prices, simulated trades, no forward or live record. Code `arbbot/ict/prop_swing.py`, rule `rsi2_both_3.0atr`.

It is **not an ICT entry**. The ICT entries tested beside it (discount, sweep, change in state of delivery) all lost after
costs. It keeps the notes' trend bias and opposing-liquidity exit; the entry is the plain 2-day RSI baseline, a widely
published idea (attributed to Larry Connors; no source was checked for this card).

## Rules

Markets: US500, US100, US30, US2000. Daily chart, one check a day near the cash close (16:00 New York).

| | Long | Short |
|---|---|---|
| Trend | close above the 200-day average | close below it |
| Entry | RSI(2) under 10 | RSI(2) over 90 |
| Stop | 3 x ATR(14) below entry | 3 x ATR(14) above entry |
| Exit | a close above yesterday's high | a close below yesterday's low |
| Time exit | 10 trading days | 10 trading days |

One position per market. Fill just after the decision (one-minute test) or at the next day's open (daily test).

## Results after costs

Costs: spread (assumed), one extra spread on stops, 6% a year financing on longs and 2% on shorts.

| Test | Trades | Win % | Net R a trade | t |
|---|---|---|---|---|
| Chosen on: five index markets, 2011-2018 | 365 | 68.5 | +0.074 | 2.47 |
| Holdout: same markets, 2019 to 2026-11 (**missed** the 1.65 bar) | 447 | 67.6 | +0.043 | 1.57 |
| Unseen: SPY, QQQ, DIA, IWM, 1993 to 2010-11 (**passed**) | 519 | 64.7 | +0.061 | 2.60 |
| Unseen: CAC, Euro Stoxx, ASX, Hang Seng (**failed**: US only) | 501 | 63.3 | +0.012 | 0.53 |
| US four, 2011 to 2026-12-24 (SPY, QQQ partly seen) | 723 | 68.6 | +0.061 | 2.39 |
| US four, 2023 to 2026-12-24 | 194 | 68.0 | +0.053 | 1.19 |

About 45 trades a year over the four markets. Losing years since 2011: 2018 (-0.6R), 2019 (-7.3R), 2023 (-1.4R); 2026 is
+0.6R so far. On the one-minute US100 and US500 data the average win is +0.35R and the average loss -0.51R.

Part of this is the market rising: holding for three sessions from any uptrend day made +0.02 to +0.04R before costs,
against +0.08R for these trades.

## Challenge replay

Open trades marked to market; the worst points of all positions are added together. Rules generic and assumed. Risk per
trade was picked on 1993-2010 (highest pass share), then read on 2011-2026. Every Monday is a start (834); starts overlap.

| Rules | Risk a trade | Pass | Fail | Unfinished | Median time to pass | Pass with the edge removed |
|---|---|---|---|---|---|---|
| 2-step 8%/5%, daily 5%, max 10%, best day <= 40% | 1.5% | 65.7% | 24.2% | 10.1% | 2.2 years | 12.9% |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 1.0% | 54.9% | 36.4% | 8.6% | 1.8 years | 13.1% |
| 2-step 10%/5%, daily 5%, max 10%, min 4 days | 2.0% | 50.8% | 41.9% | 7.3% | 1.3 years | 24.8% |

## Limits

- Slow: 1.3 to 2.2 years for a median pass. Needs a firm with no time limit and no inactivity rule it would break.
- Holds about 4 to 5 days, overnight and over weekends. Unusable at firms that force a flat close each day, as many futures
  evaluations do, and in funded accounts that ban weekend holding.
- The four markets fall together: four open positions at 1.5% are 6% at risk.
- The edge is small, about 0.06R a trade. ETF bars stand in for the index CFDs; a firm's spread and swap may differ.
- 281 trials were run in this research family. The pre-2011 US test is the main evidence, because it was frozen first.
- Daily bars after 2010-11 for DIA and IWM were read once, here. No untouched data remains; only new days can add evidence.
