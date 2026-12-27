# 36. Fresh start: gaps, stretched crosses and pair ratios [Experimental]: nothing accepted

2026-12-27. The user dropped all earlier strategies and asked for new ones: at least 75% wins, a loss that does not erase many wins, a trade
every two weeks, a gain in each of the last five years, at most two losing months a year. HistData to 2026-11-13, net of assumed costs and
financing. Chosen on 2011-2021, then read on 2022-2026 (a period already read in many earlier rounds, so not a clean holdout). Scripts and
output: `results/ict/fresh-start` (the scripts read price files from the session's scratch folder).

A version passed when it had t above 2, at least 60% wins and an average loss of at most 2.1 average wins on 2011-2021.

| Idea, buys and sells | Versions | Gained 2011-2021 | Passed | Passed ones on 2022-2026 |
|---|---|---|---|---|
| Opening gap closes back to yesterday's close, eight indexes | 9,000 | 17% | 43 | 57.7% wins, -0.021R |
| Forex pair stretched from its average comes back, nine pairs | 1,587 | 13% | 4 | 64.6% wins, -0.005R |
| Ratio of two linked markets comes back (US100/US500, gold/US500, EURUSD/GBPUSD, AUDUSD/gold) | 648 | see `ratio.txt` | 0 | none |

## Nearest miss: AUDCAD

Close two standard deviations from the 20-day average; trade back at the next session (20:00 New York), stop 1.5 and target 0.75 average
day ranges, eight sessions at most.

- 2011-2021: 171 trades, 73.7% wins, +0.099R, t 2.05. 2022-2026: 66 trades, 74.2% wins, +0.100R, t 1.29. A loss is 2 wins.
- Random entries with the same exits win 65% and lose 0.03R. They do as well 0.6% of the time on the old years and 5.6% on the new.
- By year from 2022: +1.33, +1.82, +1.95, +2.11, **-0.63R**. Losing months: 3, 2, 2, 1, 3. About 14 trades a year.
- Rejected: 2026 is down, too many losing months, too few trades. It was also one of 4 survivors from 1,587 versions.

## Bug checks

On random prices the gap code makes about zero (t between -1.5 and 1.0). The first cross check, six random worlds, showed -0.05 to -0.11R.
With 24 new worlds and financing also removed it is -0.01 to -0.02R, all t under 1.2 in size, so no edge comes from the code. A replay of the
AUDCAD entries (same exit code, separate entry list) gave the same result for every trade.

## Can the wish list be met?

`months.py` simulates a made-up strategy that truly wins 75% with trades at random times. Assumptions: trades are independent, and the edge
never changes, which is kinder than real markets.

| Trades a year | A loss is | Losing months a year | At most 2 in a given year | In all five years |
|---|---|---|---|---|
| 26 | 1 win | 1.4 | 83% | 40% |
| 26 | 1.5 wins | 3.0 | 40% | 1% |
| 26 | 2 wins | 3.1 | 36% | 1% |
| 130 (five strategies together) | 1 win | 0.4 | 99% | 97% |
| 130 | 1.5 wins | 1.5 | 82% | 37% |

So the losing-month limit suits several unrelated strategies counted together, not each strategy alone.
