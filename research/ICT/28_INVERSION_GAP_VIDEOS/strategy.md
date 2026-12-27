# 28. Inversion gaps from seven videos, and our own mix [Experimental]

2026-12-27. **Failed.** Neither the video model nor our versions of it held up on 2023 to 2026-11-13. Prices are real US100
one-minute bars (HistData CFD), trades are simulated, costs are assumed at 0.01% of price a round trip (about 2.9 points at
29,000). Code `arbbot/ict/ifvg.py`, config `configs/ict/ifvg23.json`, output `results/ict/ifvg23`.

## What the videos teach (transcribed by speech recognition, 51 minutes)

Target first (stacked, "engineered" highs or lows); a first sweep of a session or day level into a higher-timeframe gap; a
fast, strong close through the opposing gap ("inversion"); entry at that close; stop under the swing or the gap; 1R to 2R;
move to break-even at the first internal high; mostly 09:30 to 11:00 New York on NQ. The videos contain no trade record. The
95% win rate is reported by the user; it is not stated in these seven videos, and one of them shows a top-rated close that loses.

## The model as taught, 1:1, one trade a day

| Break-even at | Period | Trades | Win / loss / flat | Wins if flats are ignored | Net R a trade |
|---|---|---|---|---|---|
| never | 2011-2022 | 690 | 350 / 340 / 0 | 51% | -0.044 |
| never | 2023-2026 | 214 | 109 / 105 / 0 | 51% | -0.034 |
| +0.3R | 2011-2022 | 690 | 231 / 228 / 231 | 50% | -0.051 |
| +0.3R | 2023-2026 | 214 | 75 / 61 / 78 | 55% | +0.012 |

Moving to break-even turns losers and winners into flats at about the same rate, as it does on random prices. Counting
flats as "not lost" lifts the figure to 71% (84% with break-even at +0.05R) without adding profit.
Coded reading: entry timeframes 1, 2, 3 and 5 minutes; inversion within five bars; body at least 60% of the bar; close no
further past the gap than half the risk; two or more untaken 5-minute swing highs above. The 30-second charts, order
blocks, news and the trader's own judgement are not covered.

## Search and frozen rules

34,176 parameter sets on 2011-2022 (family total now 34,762). Frozen and pushed (commit c0b0539) before 2023 on was read.

| Rule | 2012-2022: R a trade (t) | 2023 to 2026-11: R a trade (t) | Result |
|---|---|---|---|
| T1 video model, tweaked: 5-minute, sweep, gap tap, stacked target, 1.5R | +0.074 (2.30) | -0.037 (-0.69) | failed |
| T2 our mix: with the 15-minute trend, 09:30-10:00, runner to 15:55 | +0.187 (3.39) | +0.064 (0.74) | failed |
| T3 our mix: longs after a weak day, sweep, runner | +0.182 (3.25) | +0.084 (0.97) | failed |

T1 also failed on US500 and gold in 2011-2022; T2 had t 1.9 on US500 and 0 on gold.

## Account of five parts

T1, T2 and T3 at 0.25%, 0.15% and 0.30% risk, plus cards 27 (25% of the account) and 25 (45%) on US100. 2023 to 2026-11:
+8.0% a year, worst drop -7.2%, t 2.36 (passed), t 1.72 at double costs. The three gap rules alone made +1.1% a year, so the
dip rules carry it, and their years from 2019 had been seen before. 2025 +8.9% with four losing months; 2026 +1.7% with six.

## Losing months

One or two losing months a year needs an annual Sharpe near 4 (normal monthly returns). The best account here had 1.5 on the
data it was chosen on and 1.2 after.

## Checks

- Random prices: no profit once steps inside the minute are fine. The first break-even version assumed a good order of
  events inside a minute and earned +0.01 to +0.04R on random prices; it was replaced before real data was read.
- An independent minute-by-minute replay matched 354 of 360 trades; the other six are on shortened sessions, where the
  replay did not close at the session's end and the engine did.
- 2023 has missing hours from February to July. 2023 on is now used for this family; only new data can test it again.

## Follow-up: every version on 2023 to 2026-11 (2026-12-27, after the test was read)

The test above covered three frozen rules only. All 34,176 versions were later run on 2023 to 2026-11 (`results/ict/ifvg23-all`).
This is description, not a clean test. 30,336 versions had some higher-timeframe filter and 16,128 a daily one.

- 39.5% made money after costs. Of the 1,585 with t above 1.65 on old data, 68.5% stayed profitable and 134 had t above 1.65 again.
- Five met the user's aim in 2026 (at most two losing months, 50% wins, weekly trades, profit). None had t above 1.65 on both
  periods, and each had five or more losing months in at least one of 2023-2025. None of the 34,176 kept to two losing months every year.
- One group did better than the frozen T2: 15 and 30-minute inversions with the 15-minute trend, 09:30-12:00, stop at the swing,
  break-even after 1R, no target, out at 15:55. The plain version (at most two trades a day): 2011-2022 +0.071R, t 2.50; 2023 to
  2026-11 +0.096R, t 1.98; profitable in each year from 2018; 2026 +4.7R with five losing months; 37% wins. At double costs t is
  1.58 and 1.52. Of 554 neighbouring versions 75% made money on old data and 91% after. US500 lost on old data; gold was
  positive in both periods without reaching t 1.65.

So "failed" stands for the three frozen rules, but not for every inversion-gap rule. This group was found after seeing the
results and needs new prices to be tested.
