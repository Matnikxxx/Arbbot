# 31. Every-candle pattern search and the weekly flush [Experimental]

2026-12-27. HistData minute bars to 2026-11-13. Prices are real, trades simulated, costs assumed (0.01% a round trip, plus
6% a year financing on US100 and gold, 2% on forex). Engine: `arbbot/ict/candles.py`; scripts and output: `results/ict/candles31`.

## The search

Every one-minute candle from 2011 on US100, US500, gold, EURUSD, GBPUSD, USDJPY and AUDUSD was described by 151 facts (daily, 4h, 1h,
15m, 5m trend and structure, swept or broken levels, gaps, MMXM, SMT, news days, sessions). Ten one-minute to 15-minute entry triggers
were combined with every set of up to three facts, both sides, six exits. That is up to about a billion overlapping
combinations, so any single good history means little.

- **Intraday exits: failed.** Patterns re-learned each year on the past only, with week-to-week t above 4: +0.19R before, -0.04R the year
  after. A search on shifted (scrambled) results: +0.20R, then -0.03R. The yearly account of ten patterns lost in each of 2023-2026.
- **Exits held up to five days: failed as a whole** (t above 4: +0.28R before, -0.03R after). The gold account made +0.08R a trade
  on 482 trades, t 1.21.
- Checks: facts rebuilt with the future cut off are identical; 32 random-price worlds average 0.000R. One bug was found and fixed
  before mining (month-end and payrolls-week facts depended on the days present in the file).

## What stood out: the weekly flush (buy only)

One gold pattern was picked in each of the four yearly re-learnings:

1. Volatile: the last 5 days' average range is more than 1.25 times the 60-day average, through yesterday.
2. Flush: today price has traded below last week's low, and is still below it.
3. Turn: a 15-minute candle dips under the previous candle's low, closes back above that low and above its 20-candle average.
4. Buy the next minute's open. Stop one 14-day average range below, target the same distance above, out after about five trading days.
   First signal of each day only; trades from different days can be open together.

| Market | 2011-2022 | 2023 to 2026-11 |
|---|---|---|
| Gold (learned here) | 77 trades, 77% wins, +0.46R | 29 trades, 69% wins, +0.42R, weekly t 2.26 |
| US100 (not used to learn) | 162 trades, 58% wins, +0.14R | 42 trades, 62% wins, +0.19R, weekly t 1.11 |
| US500 | 158 trades, +0.12R | 53 trades, -0.04R |
| Four forex pairs | 280 trades, -0.17R | 108 trades, 0.00R |

The mirrored sell loses. A separate replay in plain pandas matched all 29 gold trades. The 29 trades come from 12 weeks: random gold buy weeks did as
well 6% of the time, and on US100 (19 weeks) 17% of the time.

## Four-part account

Half the account in each dip rule of card 29, plus 1% risk on each flush trade on gold and on US100. Marked to market daily.

| | 2012-2022 | 2023 | 2024 | 2025 | 2026 to Nov 13 |
|---|---|---|---|---|---|
| Return, % | 12.5 a year | 19.8 | 4.9 | 26.6 | 11.4 |
| Losing months | 0 to 7 a year | 4 | 4 | 3 | 2 |

383 trades since 2023, 61% wins (55% in 2026), 1.9 a week, a new trade in 184 of 202 weeks. Worst drop -7.9% since 2023 and **-23.5%
in 2012-2022**. With doubled costs 2023-2026 returns are 17.2, 2.1, 23.8 and 8.7% with 4, 6, 3 and 3 losing months. Counting only
closed trades, the losing months are 1, 3, 2 and 1.

## Limits

- The four parts were put together after their 2023-2026 results were seen. This is not a clean test; only new prices are.
- US100 flush was added because it did well on both periods; US500, which did not, was left out. Without it 2026 is +4.1% with four losing months.
- All parts buy, and three of the four hold US100, so a long fall hurts them together.
- HistData lacks hours in February to July 2023, and US100 has no flush trades in 2023. No December 2026 data yet.
