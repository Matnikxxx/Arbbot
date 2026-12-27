# 25. Three Down Days (US100 and US500, buy-only) [Experimental]

2026-12-27. Buy after three falling days in a long uptrend. Real prices, simulated trades, no live record. Code
`arbbot/ict/multi.py` (model `down3`), configs `configs/ict/multi13.json`, `multi14.json`, `down3_check.json`; outputs
`results/ict/multi13`, `multi14`, `down3-history`, `down3-recent`. Not an ICT entry. A relative of cards 23 and 24.

## Rules

Markets: US100 and US500. Check once a day at 15:50 New York, using the price at 15:50 as the day's close.

1. Buy when the price is above its 200-day average and has closed lower three days in a row. Buy straight away.
2. Half the account in each index, so at most 100% in total and no borrowed money.
3. Sell at 15:50 when the price is above its 5-day average, or on the tenth trading day.
4. No stop loss in the tested rule.

## Results after costs (assumed spread, half a spread of slippage, 6% a year overnight fee)

| Period | Trades | Win % | Average trade | t |
|---|---|---|---|---|
| 2011-2018, chosen on | 134 | 70.9 | +0.30% | 2.07 |
| 2019 to 2026-11-13, unseen by this rule (**passed**) | 134 | 79.9 | +0.79% | 4.10 |
| 2026 to 11-13 | 24 | 83.3 | +0.96% | 3.89 |
| 2026 to 12-23, on SPY and QQQ five-minute bars | 25 | 80.0 | +0.81% | 3.04 |
| Before 2011, SPY, QQQ, DIA, IWM daily, next-open fill (**passed**) | 350 | 68.6 | +0.30% | 2.58 |

Account with half in each index: 2012-2018 +2.8% a year, worst drop -9.6%; 2019-2026 +6.8% a year, worst drop -9.3%.
By year: 2012 4.6, 2013 7.0, 2014 4.4, 2015 -1.3, 2016 -3.5, 2017 5.5, 2018 3.0, 2019 2.4, 2020 -0.2, 2021 19.3, 2022 -3.4,
2023 6.4, 2024 18.6, 2025 -0.1, 2026 12.7 (to November 13).

## Checks

- A second program written from scratch on the raw files gave the same win rates (before the clock fix below).
- Buying at 15:58 instead of 15:50: the same result.
- Random buy days in the same uptrends, same exits: +0.16% a trade, 63% wins; best of 200 tries +0.47%. The rule: +0.79%.
- The gap models of round 13 show no edge on random prices.

## Correction found by these checks

From 2019 HistData changes its clocks on European dates. `histdata.parse` read those bars as New York time, so about four
weeks a year were one hour early, and the daily rules skipped them. Fixed 2026-12-27, with a test. 2011-2018 is
unchanged, so no rule choice changed. Before the fix the 2019-2026 result was 123 trades, 79.7% wins, +0.80%.
**`multi13/report.md` and `index12-dip/report.md` were made before the fix**, as were the 2019-2026 HistData figures in cards 11,
12, 22, 23 and 24. They have not been re-run.

## Limits

- **It does not trade every week**: a new trade in about one week in five (17 trades a year; 25 in 2026).
- 2025 and 2020 were flat; 2015, 2016 and 2022 lost. Resampling 2019-2026 months at half size: 1 year in 8 loses,
  middle +7%. That period was better than 2012-2018, so plan for less.
- No stop: the worst trade lost 6.8% of its position, and both indices usually fall together.
- It failed elsewhere: FTSE and CAC qualified on 2011-2018 and made nothing after; the Hang Seng and DIA lost. Two down days
  instead of three did not qualify.
- One of 14 ideas in round 13 and after 373 trials in this family. US100 and US500 were seen before under similar rules.
- HistData has no usable data for February 22 to July 28, 2023, so those months are untested. Spreads are assumed.
