# 43. Snap-back on crosses never tested before [Experimental]: plan

Written 2026-12-27 before any price of these markets was read.

**Why.** Every busy rule on file trades the markets of cards 37 to 41 again. The effect of card 39 (linked crosses come back after a stretch) has
not been tried on other crosses, so all their prices from 2011 to 2026 are unread. That makes this a clean test.

**Markets.** Main group, no yen: EURCAD, EURAUD, CADCHF, GBPCAD, GBPAUD, AUDCHF, NZDCHF, EURNZD, GBPNZD. Second group: CADJPY, AUDJPY, NZDJPY,
NZDUSD, XAGUSD, WTIUSD. HistData minute bars, assumed cost 0.02% a trade (0.05% silver and oil) and 2% a year financing.

**Steps, in this order.**

1. Run the rule of card 39 unchanged on each market. Read 2011-2021 only.
2. Choose markets, and at most small changes to the rule, on 2011-2021 only. Write the choice into this card and commit it.
3. Read 2022-2026 once for that choice. Any later change is reported as made after reading.

**Target.** 80% wins or more, loss of at most 4 wins, 24 or more trades a year, up in each year 2022-2026, and fewer losing months in 2026 for all
five together.

## Choice, written before 2022-2026 was read on these markets

Step 1 failed: card 39's rule on eight of the nine main crosses won 74.1% and lost 0.044R a trade in 2011-2021.

Step 2 searched dips and strength on 2011-2021 (about 300,000 versions on eight crosses). As a whole it found no more good versions than shuffled signals did (730 against 679 with
80% wins, loss up to 4 wins and t above 2). One group stood out on two NZD crosses, and grew stronger when GBPNZD was added (t 4.53 to 4.77).

**Chosen rule.** Buy EURNZD, GBPNZD and NZDCHF. Close below the 200-day average, with at least three of the six strength signs (the mirror of card 37's
signs). Limit a quarter of an average day range below the close, from 20:00 to 16:39 New York. Stop 3 ranges, target 0.5 range, ten days at most.

2011-2021: 251 trades, 91.6% wins, +0.096R, t 4.77, loss 3.5 wins, 11 of 11 years up. **It passes if, on 2022-2026, it wins 80% or more, gains, and beats
random days with the same order and exits.** 2022-2026 will be read once for this rule.

## Result of the one read

**Failed.** 2022-2026: 118 trades, 79.7% wins, -0.013R (+2.2, -0.8, +0.8, -4.0, +0.2R by year). Rejected. A rule with t 4.77, 11 of 11 years up and stable
neighbours on old data had nothing left on unread data.

## Second choice, written before 2022-2026 was read on it

The last group (CADJPY, AUDJPY, NZDJPY, NZDUSD, silver) was searched on 2011-2021. WTIUSD was dropped: the site offers no 2024 file. Card 39's rule failed there
too (-0.050R on the yen crosses and NZDUSD, -0.016R on silver).

**Chosen rule.** Sell silver (XAGUSD) after a close in the lowest fifth of the day's range. Limit a quarter of an average range above the close, stop 2 ranges, out at
the first 16:39 close in profit or after five days. Assumed cost 0.05%. 2011-2021: 303 trades, 81.5% wins, +0.08R, t 3.25, loss 2.6 wins, 9 of 11
years up. Same pass test as above.

## Result of the second read

**Failed.** 2022-2026: 142 trades, 65.5% wins, -0.086R, down in every year. Rejected.

## Clean test of cards 39 and 41, planned before reading

Cards 39 and 41 were chosen after 2022-2026 had been read many times. HistData has forex prices before 2011 that no round here has read. Both rules
will be run on them unchanged, once, with the assumed cost and with twice that cost, since spreads were wider then. Pass test: gains, and beats random days with
the same order and exits.
