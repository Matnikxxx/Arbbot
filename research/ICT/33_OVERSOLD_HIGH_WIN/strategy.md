# 33. High win-rate, rare setups: US500 oversold and USDJPY four down [Experimental]

2026-12-27. Aim set by the user: rare setups that win 75% or more, gain every year for five years, at most two losing months a year, to be
stacked. HistData to 2026-11-13; assumed costs of 0.02% a trade (0.015% USDJPY) plus financing of 6% (2%) a year. Scripts and
output: `results/ict/high-win`. Results are the return on a position the size of the account.

## Search

7,340 versions (15 oversold signs, four trend filters, five exits, with and without a stop, both sides, seven markets). 243 won 75% or
more with t of 2 or more before 2022. On 2022-2026 70% of those gained and 10 met every condition (4%, against 131 of 6,894, or
2%, of all versions). **The two below were picked from those 10 after seeing 2022-2026**, so the period is not a clean test.

The version ranked first on US100 before 2022 (10-day low, close in the bottom fifth, above the 200-day average; 97% wins) failed: 86% wins but
losses in 2023 and 2025, no better than random days with the same exit (85% wins). A small target alone gives a high win rate.

## Rules

Both buy only, one position at a time.

| | US500 oversold | USDJPY four down |
|---|---|---|
| Signal | Two-day RSI below 10 at the 16:00 New York close (09:30-16:00 bars) | Four lower daily closes in a row (days run 20:00 to 16:40 New York) |
| Buy | Next 09:30 open | Next 20:00 open |
| Target | Entry plus half the 14-day average daily range | Same |
| Stop | Entry minus three average ranges | Same |
| Time limit | Open after ten trading days | Same |

RSI is the smoothed kind with alpha 0.5. The two-day RSI is a widely published idea; no source was checked here.

## Results

| | US500 before 2022 | US500 2022-2026 | USDJPY before 2022 | USDJPY 2022-2026 |
|---|---|---|---|---|
| Trades | 156 | 91 | 75 | 26 |
| Wins | 91% | 92% | 91% | 100% |
| Average trade | +0.22% | +0.34% | +0.16% | +0.43% |
| Worst trade | -10.0% | -6.6% | -3.0% | +0.2% |

| US500 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| Return, % | 10.2 | 3.3 | 5.9 | 4.7 | 6.5 |
| Losing months, closed trades | 2 | 1 | 0 | 2 | 1 |
| Losing months, open trades marked daily | 4 | 3 | 0 | 2 | 1 |

## Checks

- Random US500 days since 2022 with the same exit: 84% wins, +0.03% a trade; the rule beats 97% of 200 random sets. USDJPY beats all.
- Month-clustered t for US500: 2.59 before 2022, 3.45 after. Triple costs: +0.30% a trade.
- Exits replayed minute by minute match for USDJPY. For US500 6 of 247 differ, all in the rule's favour, because the daily version counts
  the stop first when both are touched (February 2018 and June 2026 were really wins).
- Neighbours on US500 (RSI below 5 or 15, three or four down days) gain in both periods. US100 with the same rule made nothing since 2022.

## Limits

- An average loss is 3.2%, about seven wins. Worst drop with open trades marked: about -12%. US500 lost 10% on one trade in March 2020.
- US500 lost money in 2016, and USDJPY in 2015 to 2018. 26 USDJPY trades without a loss will not last; before 2022 it lost 9% of trades.
- Both only buy, in years when US500 and USDJPY mostly rose.
