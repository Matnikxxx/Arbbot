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
