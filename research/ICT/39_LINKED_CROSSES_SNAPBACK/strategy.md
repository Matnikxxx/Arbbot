# 39. AUDCAD, NZDCAD and EURGBP snap-back [Experimental]: number 2 of 5, accepted by the user 2026-12-27, replaces card 38

2026-12-27. The user found card 38's returns too low and asked for at least 5% every year. Same data, costs and definitions as card 38.
Scripts and output: `results/ict/commodity-cross-fade` (`five.py`, `ver5`, `pair13`).

## Rules: card 38 with three changes

1. A third pair, EURGBP, another pair of closely tied economies.
2. **Three** of the six signs instead of two, still below the 200-day average for buys and above it for sells.
3. The limit is **half** an average range from the close instead of a full one.

Unchanged: cancel at 16:39 the next day, stop 1.5 average ranges, out at the first 16:39 close in profit after costs or after ten trading
days, one position per pair and direction.

## Results

| | 2011-2021 | 2022-2026 |
|---|---|---|
| Trades (48 and 45 a year) | 524 | 221 |
| Wins | 81.3% | 82.8% |
| Average trade | +0.063R | +0.095R |
| t by month | 2.52 | 2.22 |
| Average loss | 3.2 wins | 3.1 wins |
| Years up | 9 of 11 | 5 of 5 |

| | 2022 | 2023 | 2024 | 2025 | 2026 to Nov 13 |
|---|---|---|---|---|---|
| Trades | 53 | 41 | 44 | 43 | 40 |
| Wins | 85% | 88% | 84% | 79% | 78% |
| Account at 2% risk a trade | +9.0% | +6.3% | +14.8% | +6.1% | +6.2% |
| Losing months | 4 | 3 | 4 | 6 | 4 |
| Months with 2 or more entries | 11 | 9 | 11 | 11 | 10 |

Worst drop on closed trades since 2011: -12.2% at 2% risk. At most three trades were open at once.
By year before 2022 at 2% risk: +0.5, +13.0, -2.9, +3.3, +2.9, +3.2, +18.3, +7.5, +24.1, -7.9, +6.8%.

## Checks

- **Neighbours at 2% risk, worst year since 2022**: limit 0.4 +7.3%, 0.6 +2.4%, 0.75 -2.2%; stop 1.25 +6.6%, 1.75 +1.2%, 2 +1.2%; two signs +5.2%, four
  signs -3.3%; seven days +4.8%. Most stay up, but the 5% floor is not stable.
- **Costs**: twice the assumed cost: every recent year up, lowest +2.2%. Three times: 2025 -0.9%, others up.
- **Price must trade 0.03% through the limit**: every recent year up, lowest +3.1%.
- **Each pair since 2022**: AUDCAD +0.05R, NZDCAD +0.17R, EURGBP +0.07R.
- **Random days**, same order and exits: 76% to 77% wins, -0.02R and -0.01R. Random sets matched the average 0.02% of the time before 2022, 0.4% after.
- **Second replay**: the same 745 entries; 14 results differ because the closing minute is missing in the data. The random-price check of
  card 38 covers the same code at limits of 0.75 and 1.

## With card 37

At 2% a trade each, 2022 to 2026: +21.6, +12.0, +17.0, +24.2, +22.4%; 60 to 103 trades a year, 77 to 82% wins, losing months 2, 4, 3, 5, 4, at least
11 months a year with two or more entries. Worst drop on closed trades since 2011: -10.7%.

## Limits

- **Clean test on 2003-2010 prices (2026-12-27, card 43)**: 203 trades, 79.3% wins, +0.036R, t 0.87. A gain, but about half as large as since 2011, and not
  significant.
- The 5% floor was a search target read on 2022-2026: two of 3,351 versions that had passed on old data met it (none of 1,117 shuffled ones),
  and EURGBP was added in that search. Before 2022, five of 11 years made 2.5R (about 5%) and two lost. A year under 5%, or a losing year,
  should be expected.
- The average trade is small, so spread matters. Check the broker's spreads on all three pairs.
- Several trades can be open at once, so more than 2% can be at risk. A gap can lose more than the stop.
- No order has been placed. A forward test without money started on 2026-12-28 (`forward/README.md`).
