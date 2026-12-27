# 27. Index Bounce (US100 and US30, buy-only) [Experimental]

2026-12-27. Trades nearly every week with about 60% wins. Real daily prices of QQQ and DIA standing in for US100 and US30,
simulated trades, no live record. Code `arbbot/ict/multi.py` (`dip_arrays`, `account_report`), config
`configs/ict/bounce22.json`, rule `half_higher_notrend`, set `us100_us30_buy`; outputs `results/ict/bounce22` and
`bounce22-account`. Not an ICT entry.

## Rules

1. After the 16:00 New York close, a market that closed in the lower half of its day's range gives a buy signal.
2. Buy at the next open. One position a market.
3. Sell at the next open after the first close above the previous day's close, or after ten trading days.
4. No trend filter and no stop loss in the tested rule.

## Results after costs (0.02% a round trip, 6% a year overnight fee)

| Fill | Period | Trades | Win % | Average trade | t | Weeks with a buy | Half the account in each: a year / worst drop |
|---|---|---|---|---|---|---|---|
| Signal close (the registered test) | 2000-2018, chosen on | 2,564 | 67.6 | +0.09% | 2.03 | 95% | +4.8% / -26% |
| same | 2019 to 2026-12-24 (**passed**) | 1,091 | 68.6 | +0.19% | 3.18 | 95% | +12.5% / -18% |
| same | 2026 | 134 | 60.4 | -0.02% | -0.24 | 96% | -1.9% for the year |
| Next open | 2000-2018 | 2,564 | 58.9 | +0.07% | 1.53 | 95% | +3.5% / -30% |
| same | 2019 to 2026-12-24 | 1,091 | 60.1 | +0.18% | 3.22 | 94% | +12.2% / -22% |
| same | 2026 | 134 | 53.0 | +0.13% | 1.12 | 94% | +8.6% for the year |

With the full account in each market (up to twice the account): next open 2026 +15.9%, worst drop since 2019 -41%, before 2019 -54%.

## Weak points

- **2026 depends on the fill**: +8.6% at the next open, -1.9% at the close. The next-open version is advised because it can be
  traded, but it was picked after seeing both, and on 2000-2018 its t of 1.53 would not have qualified.
- Bad years at half size, next open: 2018 -15.8%, 2022 -8.5%, 2005 -6.3%, 2002 -6.1%. 2020 (+45%) lifts the average.
- Random buy days with the same exits win 59% and make +0.09% a trade since 2019 (best of 200 tries +0.17%). The win rate comes
  from the exit; the edge over random is about 0.09% a trade.
- US30 is the weak half: +0.09% a trade since 2019, t 1.52, against +0.28%, t 3.88 for US100.
- No stop: the worst trade lost 8.8% since 2019 and 13.7% before. Both markets fall together.
- One of 48 trials in its round, 586 in the family; the test years were seen under related rules.
- Index CFD spreads and fees are assumed; ETF opens stand in for the CFD price at 09:30.

## Rejected on the way

- Round 17: opening-range, last-half-hour and trend rules on US100, gold and nine forex pairs: none qualified.
- Rounds 18 and 19: intraday noise-band momentum on US100. 39% wins; t 1.51 from 2019 alone. With the card 25 rule on US100 it made
  +20.6% in 2026 to November 13 at twice the account. On US30 (DIA, 1,608 trades from 2020) it **lost**: -0.013% a trade,
  t -1.41 (`momentum18-etf`). The user declined it for its win rate.
- Round 20: the same entries with targets: up to 62% wins and no profit. Round 21: overnight holds: best t about 1.5.
