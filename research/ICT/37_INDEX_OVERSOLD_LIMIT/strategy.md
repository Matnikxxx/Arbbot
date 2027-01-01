# 37. US100 and US500 oversold limit order [Experimental]: number 1 of 5, accepted by the user 2026-12-27

2026-12-27. HistData minute bars to 2026-11-13. Net of an assumed 0.02% a trade and 6% a year financing. R is the amount lost at the stop,
before costs. Scripts and output: `results/ict/oversold-limit` (the scripts read price files from the session's scratch folder).

## Rules (buys only, each index on its own)

Daily bars are 09:30 to 16:00 New York. "Average range" is the mean high-low range of the last 14 days.

1. After the close, count these six signs. At least three must be true:
   RSI(2) below 10; close in the lowest fifth of the day's range; three down days in a row; lowest close of ten days;
   close more than 1.5 standard deviations below the 20-day average; a one-day fall of more than 0.75 average ranges.
2. From 16:05 place a buy limit half an average range below the close. Cancel it at 16:05 the next trading day. No fills between
   16:40 and 20:00.
3. Stop 2.5 average ranges below the entry (3.5% of price on average). No fixed target.
4. Sell at 16:05 on the first day that closes above the day before, or after five trading days.
5. One position per index at a time. No trend filter.

RSI(2) here uses exponential smoothing with weight 0.5.

## Results

| | 2011-2021 | 2022-2026 |
|---|---|---|
| Trades (20 and 29 a year) | 222 | 140 |
| Wins | 73.0% | 72.9% |
| Average trade | +0.153R | +0.174R |
| t by month | 3.60 | 2.93 |
| Average loss | 1.46 wins | 1.11 wins |
| Years up | 11 of 11 | 5 of 5 |

| | 2022 | 2023 | 2024 | 2025 | 2026 to Nov 13 |
|---|---|---|---|---|---|
| Trades | 50 | 19 | 18 | 27 | 26 |
| Wins | 68% | 68% | 67% | 85% | 77% |
| Total R | +5.6 | +2.7 | +1.0 | +8.0 | +7.2 |
| Account at 1% risk a trade | +5.7% | +2.7% | +1.0% | +8.3% | +7.4% |
| Account at 2% risk a trade | +11.6% | +5.4% | +1.9% | +17.1% | +15.3% |
| Losing months | 3 | 1 | 3 | 1 | 3 (one is -0.00R) |
| Months with 2 or more entries | 11 | 4 | 7 | 5 | 6 |

Worst drop on closed trades since 2011: -4.0% at 1% risk, -7.8% at 2%. Open losses are not included. Trades last 1.9 days on average.

## Checks

- **Random prices**: 24 made-up worlds without costs, 1,481 trades of this rule: +0.013R, t 0.72. All signs and entries together: about zero.
- **Second replay** written separately, reading the minute prices directly: the same 362 trades and the same result on each.
- **Random days**, same limit order and exits: 66% wins and +0.03R before 2022, 63% and +0.02R after. Random sets matched the rule's average
  0.01% and 0.02% of the time. This does not correct for the number of versions tried.
- **Shuffled signals**: of versions that passed on 2011-2021 (70% wins, loss at most 2.1 wins, t above 2, at most two years down), 73% of the
  real ones gained after 2021, against 45% and 30% of shuffled ones; 7% against 0% gained in all five years.
- **Three times the costs**: +0.16R since 2022. **Price must trade 0.05% through the limit**: +0.17R.
- **Each index alone since 2022**: US100 69% wins, +0.15R; US500 77%, +0.20R; both up in all five years.
- **One trade only when both signal on the same day**: 93 trades since 2022, 72% wins, +0.18R, all five years up; nine of 11 years up before.

## How it was chosen, and limits

- **Clean test on daily prices before 2010-11 (2026-12-28, card 44)**: 667 trades, 63.9% wins, +0.038R, t 1.94, better than random days. About a quarter of
  the backtest average; it lost before 1993.
- 143,572 scored combinations (sign, trend filter, entry, exit, market group, side). They overlap heavily.
- It was picked after its 2022-2026 results had been seen. By old data alone, asking for every year up and then the fewest losing months, it
  comes second of 30; the first made money but had one losing year. Those 30 later won 67% on average and 73% of them gained, so expect less
  than the table: roughly 67 to 70% wins.
- 2022-2026 was also read in earlier rounds with related dip rules. Only new prices are a clean test.
- Both indexes often lose together: with 2% on each, a bad day costs about 4%. A gap can lose more than the stop.
- **It does not carry over to other indexes.** The same rule, unchanged, on Japan, UK, France, Australia and Hong Kong made -0.06 to +0.07R before
  2022 and -0.05 to +0.08R after, 50 to 67% wins (checked 2026-12-27, `results/ict/us100-strong-day/code/wi.py`).
- 2023 has missing hours from February to July, so trades there may be missing. A sell version did not pass.
- Trades come in bursts. In 2023 and 2025 fewer than half of the months had two entries.
- No order has been placed. A forward test without money started on 2026-12-28 (`forward/README.md`).

## Pine script (2027-01-01)

`pine/strategy1_index_dips.pine` has these rules for TradingView (5-minute chart). It was run with PineTS 0.13.2, an open-source Pine engine, on HistData five-minute bars of both indexes for November 2021 to
2022 and September 2025 to November 2026. After a 45-day start-up, all 82 trades of the minute backtest appear with the same exit time, and 74 with the same five-minute entry bar. Seven enter earlier because
the HistData feed stops at 16:15, so an order left open then fills at 18:00 instead of waiting for 20:00; one enters 15 minutes later because the script needs a full tick through the limit. It was not
compiled on TradingView. Overnight financing is not included in the script.
