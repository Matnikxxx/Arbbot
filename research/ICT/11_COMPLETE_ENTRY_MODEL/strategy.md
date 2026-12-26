> **VOID (2026-12-26): the results in this file came from a look-ahead bug.** The entry engine placed its limit order
> when the FVG formed, sometimes before the MSS bar that confirms the setup, so it filled trades using knowledge of a
> later breakout. On random noise it "made" about +0.9R a trade. Fixed in `arbbot/ict/silver_bullet.py`. Corrected
> results: `research/ICT/22_PROP_CHALLENGE_SEARCH/strategy.md`. Do not trade on the numbers below.

# 11 Complete Entry Model (CEM), saved strategy card

Status: **requires further research** (Experimental). Not validated for trading. Results: `../RESULTS.md`
(Run 3); trades: `../CEM_JOURNAL.md`. Code: `arbbot/ict/cem.py`. Frozen config: `configs/ict/cem.json`.

## Rules (frozen 2026-12-15)

Markets: Nasdaq-100 and S&P 500 index CFDs (HistData NSXUSD, SPXUSD), 1-minute bars, New York time.

1. Windows: London 03:00-04:00 (reference range 02:00-03:00, flat by 09:30), NY AM 10:00-11:00
   (reference 09:00-10:00, flat by 16:00), NY PM 14:00-15:00 (reference 13:00-14:00, flat by 16:00).
2. Sweep: price trades below the reference low (long) or above the reference high (short).
3. A bar closes back inside the reference range.
4. Structure shift: a close beyond the last confirmed 2-bar swing on the other side, with a
   displacement candle (body >= 1.5 x ATR(20), body >= 70% of range) before or at it.
5. Entry: limit at the near edge of the first fair value gap formed within 3 bars after the shift.
   Fills only if price trades through it before the window ends; cancelled if the setup breaks.
6. Stop: beyond the sweep extreme. Target: the opposite side of the reference range.
7. Skip if reward-to-risk < 2. One trade per window.
8. Stop trading for the day after a trade has closed at a loss (fixed 2026-12-15 to count only losses
   already closed at the time of the next fill; this changed no holdout trade).
9. Risk a fixed fraction (for example 1%) of the account per trade.

## Evidence summary

Holdout 2025-12-01 to 2026-11-12 (read once): NSXUSD 35 trades, +0.88R mean, +30.6R; SPXUSD 30 trades,
+1.48R mean, +44.3R. Costs are assumed spreads (1.5 and 0.5 points). See RESULTS.md for the limits.
