# 41. Buy the dollar after a dip in a quiet market [Experimental]: number 4 of 5, accepted by the user 2026-12-27

2026-12-27. Aim set by the user: 90% wins. HistData minute bars to 2026-11-13. Net of an assumed 0.015% a trade and 2% a year financing. R is the
amount lost at the stop, before costs. Scripts and output: `results/ict/dollar-dip-calm` (the scripts read price files from the session's
scratch folder).

## Rules (USDJPY buys and AUDUSD sells only, each pair on its own)

A day runs from 20:00 to 16:39 New York. "Average range" is the mean high-low range of the last 14 days.

1. The dollar is at its weakest close of 20 days: USDJPY at its lowest close, or AUDUSD at its highest.
2. The market is quiet: the mean day range of the last five days is below that of the last 60 days.
3. From 20:00 place a limit a quarter of an average range further on: below the close for USDJPY buys, above it for AUDUSD sells. Cancel at 16:39
   the next day.
4. Stop 2.5 average ranges from the entry.
5. Out at the first 16:39 close in profit after costs (0.03% from the entry), or after ten trading days.
6. One position per pair at a time.

## Results

| | 2011-2021 | 2022-2026 |
|---|---|---|
| Trades (12 a year) | 132 | 61 |
| Wins | 88.6% | 96.7% (59 of 61) |
| Average trade | +0.094R | +0.144R |
| Average loss | 3.9 wins | 3.6 wins (two losses only) |
| Years up | 10 of 11 | 5 of 5 |

t by month: 2.56 and 4.13.

| | 2022 | 2023 | 2024 | 2025 | 2026 to Nov 13 |
|---|---|---|---|---|---|
| Trades | 11 | 15 | 11 | 15 | 9 |
| Wins | 100% | 100% | 91% | 93% | 100% |
| Account at 2% risk a trade | +4.4% | +4.9% | +2.4% | +2.7% | +3.5% |
| Losing months | 0 | 0 | 1 | 1 | 0 |
| Months with 2 or more entries | 2 | 4 | 3 | 5 | 3 |

By year 2011 to 2021 at 2% risk: +5.1, +2.0, +0.2, +4.7, +1.3, +4.6, +1.1, -3.1, +3.7, +4.6, +1.0%. Worst drop on closed trades since 2011: -4.5%.
A full stop costs about five average wins; the average loss is smaller because some trades leave on time.

## With cards 37, 39 and 40 (each reported separately above)

| At 2% risk a trade | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| Return | +30.8% | +30.7% | +24.7% | +36.2% | +33.1% |
| Trades | 136 | 103 | 106 | 109 | 103 |
| Wins | 78% | 84% | 78% | 83% | 79% |
| Losing months | 1 | 2 | 0 | 1 | 3 |

Worst drop on closed trades since 2011: -14.7%. 2011 to 2021: +6.2, +28.3, +7.4, +30.1, -0.3, +11.8, +42.7, +6.2, +50.6, +13.9, +28.6%. Monthly correlation
with the other three: 0.08, -0.03, -0.14.

## Checks

- **Random prices**, no costs: 1,478 trades, 82.1% wins, +0.0003R. The exit alone wins 82%.
- **Random calm days**, same buys, limit and exits: 82% and 86% wins, 0.00R and +0.05R. Random sets matched the average 0.5% of the time before 2022
  and 2.2% after. This does not correct for the number of versions tried.
- **Neighbours**: low of 10 to 40 days, quiet limit 0.9 to 1.1, limit 0 to 0.5, stop 1.5 to 3, 5 to 20 days: all positive in both periods, and
  nearly all up in each recent year. Without the quiet rule the average since 2022 falls to +0.04R and 83% wins.
- **Costs three times as high, or 5% a year financing**: little change. The profit exit moves with the cost, which softens this test.
- **Second replay** written separately: the same 193 trades. Four results differ (by up to 0.33R, never win
  against loss): the closing minute is missing in the data and each version sold at its next price.

## What was rejected on the way

- 90%-win versions of index dips (close more than two standard deviations below the 20-day average, US100, US500 and USDJPY: 88% then 93% wins).
  About 95% of the index trades were already trades of card 37, so it would only have doubled that risk.
- Of 1,629 versions with 90% wins and a loss of at most five wins on old data, 23% kept 90% later (8% and 7% of shuffled ones). In the second
  search, limited to markets that cards 37 to 40 do not trade, the group as a whole did no better than shuffled signals: 58% against 70% gained later.

## Limits

- **Failed a clean test on 2001-2010 prices (2026-12-27, card 43)**: 157 trades, 79.0% wins, -0.031R, down in six of ten years. Trading it is not
  supported by this evidence.
- **It is a bet on a strong dollar.** The mirror rule, selling the dollar after a rise, lost in both periods (-0.04R and -0.10R). The dollar rose
  against both currencies over most of 2011 to 2026. A long dollar fall would hurt this rule.
- USDJPY and AUDUSD were picked from six dollar pairs. The same rule on EURUSD, GBPUSD, USDCAD and USDCHF gave -0.07 to +0.04R.
- It was chosen after seeing 2022-2026, among a very large number of versions. Expect 88 to 90% wins, not 97%.
- 2% risk earns less than 5% a year, and trades are about one a month.
- No order has been placed and no paper or forward test has been started.
