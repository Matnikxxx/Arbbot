# 26. US100 Dip (buy-only) [Experimental]

2026-12-27. The busier relative of card 25, on US100 alone. Real prices, simulated trades, no live record. Code
`arbbot/ict/multi.py` (`dip_arrays`, `dips_run`), config `configs/ict/dips15.json`, variant `plus_monday_ma5`, output
`results/ict/dips15/report.md`. Not an ICT entry.

## Rules

1. After the 16:00 New York close, US100 must be above its 200-day average.
2. Buy signal if any one is true: three lower closes in a row; a close in the bottom fifth of the day's range; a down Monday.
3. Buy at the next morning's open (09:31). One position at a time. No borrowed money.
4. Sell at the next open after a close above the 5-day average, or after ten trading days.
5. No stop loss in the tested rule.

## Results after costs

| Data and fill | Period | Trades | Win % | Average trade | t | Weeks with a buy |
|---|---|---|---|---|---|---|
| QQQ daily, at the signal close (the registered test) | 1999-2018, chosen on | 503 | 70.2 | +0.23% | 2.70 | 31% (counted from 1993) |
| same | 2019 to 2026-12-24 (**passed**) | 233 | 69.1 | +0.34% | 3.34 | 47% |
| same | 2026 | 29 | 58.6 | +0.28% | 1.07 | 50% |
| QQQ daily, next open | 1999-2018 | 503 | 66.0 | +0.21% | 2.43 | 31% |
| same | 2019 to 2026-12-24 | 233 | 66.5 | +0.37% | 3.60 | 48% |
| same | 2026 | 29 | 62.1 | +0.26% | 1.01 | 50% |
| US100 one-minute, next open | 2012-2018 | 215 | 68.4 | +0.19% | 1.89 | 50% |
| same | 2019 to 2026-11-13 | 217 | 68.2 | +0.50% | 3.16 | 47% |
| same | 2026 to 11-13 | 28 | 64.3 | +0.22% | 0.86 | 55% |
| US100 one-minute, **decided at 15:50** | 2019 to 2026-11-13 | 209 | 62.7 | +0.14% | 1.04 | 46% |

US100 one-minute, next open, whole account in each trade: 2012 5.0, 2013 2.1, 2014 10.0, 2015 6.1, 2016 -6.6, 2017 15.8,
2018 6.4, 2019 5.7, 2020 52.6, 2021 12.8, 2022 -4.1, 2023 25.0 (February to July missing), 2024 12.1, 2025 5.6,
2026 6.2 (to November 13). Worst drop -12%; on QQQ at the close it was -17% since 2019 and -21% before.

## Weak points

- **It must be decided after the close.** Decided ten minutes early it picks different days (155 of about 210 shared) and most of
  the edge goes. A rule this sensitive may be partly luck. The next-open fill was reported beside the registered fill and is
  advised because it can be traded; that advice came after seeing the results.
- **2020 made much of the profit**: without it, 182 trades, 64.3% wins, +0.36%, t 2.01.
- 2026 is ahead but not statistically different from zero.
- Random buy days in the same uptrends win 62% and make +0.17% a trade (best of 200 tries +0.41%), so most of the win rate
  comes from the exit and the rising market. Holding QQQ made 21% a year since 2019, with a -35% drop.
- One of 40 trials in its round, 441 in the family. The test years had been seen under related rules.
- It sits out when US100 is below its 200-day average (as on 2026-12-24).

## Also tested and rejected

- The same dip signs with US30 (DIA) or gold (GLD) added: no version reached t 2.5 on 1999-2018.
- Gold one-minute data, 10 rules: all lost on 2011-2018 (`results/ict/spot15-gold`).
- Nine forex pairs, bought and sold short, 10 rules: 60 to 63% wins and all lost after costs (`results/ict/spot15-fx`).
- Same-day dip buying on US100 and gold, 4 settings each: all lost (`results/ict/daydip16`).

For these, 2019 onward was not read.
