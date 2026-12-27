# 34. High win rate with fair-sized losses [Experimental]

2026-12-27. The user rejected card 33 because one loss costs about seven wins. Here a stop is at most 1.5 times the target. HistData to 2026-11-13,
assumed costs 0.015 to 0.02% plus financing. Scripts and output: `results/ict/fair-loss`.

## Search: failed

Every pair of about 50 daily facts, both sides, seven markets, four exits (stop and target of half or one average day, 1:1 and 1.5:1), walked minute by
minute: 55,763 versions with 30 or more trades before 2022. Chosen on 2011-2021, read on 2022-2026.

| Won 75% or more before 2022 | Versions | Win rate after | Average after |
|---|---|---|---|
| Real results | 174 | 61% | 0.00R |
| Shifted (scrambled) results, two runs | 196 and 133 | 61% and 62% | -0.01R and +0.01R |

Real and scrambled look the same, so a high past win rate here says nothing. Rules that agree across markets did no better.
Two of 145 strong versions met every condition in 2022-2026:

- US500, close in the bottom tenth of the day on a Monday, buy Tuesday (1.5:1): 78% then 77% wins, but 13 trades in five years, and
  looser versions fall to 50 to 67%.
- AUDUSD 20-day low in the first five days of a month (1.5:1): 78% then 73% wins, 15 trades; the same rule loses on EURUSD.

Neither is advised.

## Best match on file: gold weekly flush (rules in card 31)

Stop and target are equal, one average day each.

| | 2011-2021 | 2022 | 2023 | 2024 | 2025 | 2026 to Nov 13 |
|---|---|---|---|---|---|---|
| Trades | 70 | 7 | 4 | 9 | 11 | 5 |
| Wins | 77% | 71% | 75% | 44% | 82% | 80% |
| Result | +32R | +3.5R | +2.9R | +0.3R | +6.1R | +2.9R |
| Losing months | 0 to 2 a year | 0 | 0 | 1 | 0 | 1 |

2022-2026: 36 trades, 69% wins, average win 0.91R, average loss 0.65R. It misses the 75% aim. Trades bunch: the 29 since 2023 fall in 12 weeks, and random gold
buy weeks did as well 6% of the time. 2015 lost 1.1R. The pattern came from a very large search (card 31), which learned on data to 2022.
