# 32. US100 three rules: two dip rules and intraday momentum [Experimental]

2026-12-27. HistData minute bars to 2026-11-13. Real prices, simulated trades, assumed costs (0.02% a dip trade plus 6% a year
financing, 0.01% a momentum trade). Scripts and output: `results/ict/us100-three`. Aim set by the user: 25% a year without
relying on a mined pattern.

## Plan, fixed before the run

Three rules already on file, settings unchanged, on eight indexes in their own cash hours: the bounce and three-down-days
rules (card 29) and intraday momentum (`arbbot/ict/momentum.py`, band 1.0, both sides). Judge on 2012-2022, then read 2023 on.

## What 2012-2022 showed

The rules do not carry over to DAX, CAC, FTSE, Nikkei, Hang Seng or ASX (pooled Sharpe 0.0 to 0.2). All three pass on US100
(t 2.57, 2.47, 2.59) and are weaker on US500 (t 1.3 to 1.4). So this is a US100 strategy, and the failure abroad is a warning.
Momentum produced no Hang Seng trades because the lunch break fails the session-completeness filter.

## Rules

1. **Bounce**: US100 closes in the lower half of its 09:30-16:00 New York range: buy the next 09:30 open. Sell at the open after the first
   higher close, ten days at most.
2. **Three down days**: three lower closes in a row: buy the next open. Sell at the open after a close above the 5-day average, ten days at most.
3. **Momentum**: for each half hour of the day take the average distance from the open over the last 14 days. At each half-hour check,
   buy if price is above the higher of today's open and yesterday's close by more than that distance, sell short if below the lower one by more.
   Leave when price crosses back over the band or the day's average price. Flat by the close.
4. **Size**: multiply by 1% / (60-day daily volatility), at most 2. At "size 1" each dip rule gets half the account and momentum
   all of it, before that factor. "Size 2" is double, which needs a leveraged account.

## Results after costs, open trades valued daily

| | 2012-2022 | 2023 | 2024 | 2025 | 2026 to Nov 13 |
|---|---|---|---|---|---|
| Size 1, % | 12.3 a year, drop -12.2 | 9 | 16 | 18 | 5 |
| Size 2, % | 24.7 a year, drop -23.7 | 18 | 34 | 36 | 9 |
| Losing months | 2 to 6 a year | 4 | 1 | 3 | 4 |

- Size 2 since 2023: about 25% a calendar year, worst drop -13.6%, Sharpe 1.26, t 2.33 (2012-2022: 3.63). Fourteen of fifteen years gained; 2016 lost 13%.
- Trades: about 5.5 a week. **46% win** since 2023 (dips 58 and 65%, momentum 41%); 59% of weeks win.
- Doubled costs at size 2: 17.1% a year with a -32.5% drop before 2023; 15, 26, 29 and 4% since.
- Dropping any one rule keeps every period positive overall; without momentum 2026 is -2%.
- Whole months resampled from 2012-2026 at size 2: a year reaches 25% about half the time and loses 7% of the time; median four losing months.

## Limits

- 2023-2026 had been seen for each rule and for two pairings before (cards 27, 29 and 30), and size 2 was picked to reach 25% on average. Not a clean test.
- The dip rules have no stop. The worst day at size 2 was -9.3%; a crash overnight can cost more.
- April 2025 made 17.5% of the 36% for that year. Some 2023 hours are missing.

## Data fault found

From 2020-06-15 to about 2023-12-03 the HistData GRXEUR (DAX) file holds prices near 3,000 while the DAX was near 12,000, probably the Euro
Stoxx 50. Earlier rounds that used DAX over those years (`index_dip`, `index_dip_recent`, `multi14`, `prop_search3` and the round 26 scan) were not
re-run. None of the saved strategies trades DAX.
