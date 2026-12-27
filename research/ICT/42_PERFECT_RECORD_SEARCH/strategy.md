# 42. Search for a rule that never loses [Experimental]: nothing accepted

2026-12-27. The user asked for a 100% win rate for number 5. HistData minute bars to 2026-11-13, assumed costs as in card 41. Results are net.
Scripts and output: `results/ict/perfect-record` (the scripts read price files from the session's scratch folder).

The trade lists saved for card 41 were searched again (US100, US500, gold and 13 forex pairs; oversold and overbought signs, filters, limits and
exits). Only rules with a win rate of at least 85% and enough trades had been saved, so this is not every possible rule. Rules overlap heavily, so
the counts below are not independent.

| Rules that never lost before 2022 (25 or more trades, and 8 or more since) | Real signals | Shuffled signals |
|---|---|---|
| Rules | 201 | 249 |
| Win rate since 2022 | 86.6% | 86.4% |
| Average trade since 2022 | +0.026R | +0.031R |
| Still never lost | 13% | 14% |

With 40 or more trades before 2022 there were 9 real rules; none stayed perfect, and they won 79.0% and lost 0.08R a trade afterwards.
**A perfect past record had no predictive value here.** Shuffled signals produce as many.

The longest perfect record on a market that cards 37 to 41 do not trade was selling GBPUSD (two or more overbought signs, below the 50-day average,
limit 0.75 average ranges, target 0.25, stop 1.5, ten days): 45 wins in 45 trades. It was not accepted:

- 2.8 trades a year and about 1% a year at 2% risk. One full stop costs 6.8 wins, more than the user allows.
- Changing only the filter gives 84% wins and -0.04R since 2022; changing only the exit gives 80% and +0.02R.
- 45 wins in 45 still fits a true win rate as low as 93.6%, before allowing for the rule being picked from many.

Seven other rules with a perfect record since 2022 (four of them also before) were checked the same way. All trade 2 to 4 times a year, a full stop costs 5 to 7 wins,
and losses appear as soon as one part of the rule is changed.

No order has been placed and no paper or forward test has been started.
