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
