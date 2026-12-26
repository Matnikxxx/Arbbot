> **VOID (2026-12-26): the results in this file came from a look-ahead bug.** The entry engine placed its limit order
> when the FVG formed, sometimes before the MSS bar that confirms the setup, so it filled trades using knowledge of a
> later breakout. On random noise it "made" about +0.9R a trade. Fixed in `arbbot/ict/silver_bullet.py`. Corrected
> results: `research/ICT/22_PROP_CHALLENGE_SEARCH/strategy.md`. Do not trade on the numbers below.

# ICT Forex Session Raid Strategy (EURUSD, GBPUSD)

Forex round 3, pre-registered 2026-12-19 (`configs/ict/fx_grid.json`, run 50546309786) after the user rejected the hourly kill-zone forex model (card 14). Evidence label: **[Experimental]**; assumed spreads.

## Rules

1. London raid: the reference range is 00:00-02:00 New York. From 02:00 to 05:00, wait for a sweep of one side with a close back inside, then an MSS with displacement and an FVG.
2. New York raid: the reference range is 00:00-08:30 New York (midnight open to the 8:30 open, mentorship Ep 2, 3, 19). Same setup from 08:30 to 11:00.
3. Limit at the FVG near edge; stop beyond the sweep extreme; target the opposite side of the reference range; skip if reward/risk is below 1.5. One trade per window.
4. Exit: close half halfway to the target, move the stop to entry plus one spread, rest to the target. Flat by 12:00 New York (no holds past lunch, Ep 21).
5. Pairs: EURUSD and GBPUSD (the pairs that passed 2018-2022 for this candidate).

Config: `configs/ict/forex_session_raid.json`.

## Selection

Eight candidates (two window sets x min RR 1.5/2.0 x full-target/halfway exit) on EURUSD, GBPUSD, USDJPY, AUDUSD. Rule on 2018-2022: pair eligible if mean R > 0 and t >= 2; at least two eligible pairs; pooled win rate >= 55%; highest pooled t. Chosen: LN2, RR 1.5, halfway.

## Evidence (HistData CFD; spreads 1.0 / 1.5 pips plus one spread stop slippage; net R; EURUSD + GBPUSD pooled)

| Period | Trades | Win % | Mean R | Total R | t |
|---|---|---|---|---|---|
| 2018-2022 (selection) | 555 | 58.7 | +0.45 | +250 | 4.3 |
| 2023-2026-11 (read once) | 393 | 60.6 | +0.42 | +164 | 3.7 |
| 2021-12 to 2026-11 | 505 | 59.6 | +0.39 | +194 | 3.9 |

Card 14 (rejected) on 2023-2026: about 714 trades, 61% wins, +0.27R mean.

By year, win% / total R:

| Year | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 (to Nov) |
|---|---|---|---|---|---|---|---|---|---|
| EURUSD | 62.7 / +56.6 | 59.7 / +15.7 | 55.8 / +32.9 | 58.0 / +10.8 | 52.8 / +15.2 | 60.3 / +17.6 | 67.4 / +17.4 | 63.9 / +59.4 | 67.4 / +23.4 |
| GBPUSD | 60.0 / +25.6 | 53.2 / +8.7 | 63.0 / +34.1 | 63.0 / +36.4 | 58.0 / +13.9 | 51.3 / +17.2 | 51.1 / -3.2 | 60.0 / +10.8 | 61.1 / +21.5 |

## Replay 2026-11-02 to 2026-12-18 (Twelve Data, all 35 days present; run 50546791780)

8 trades, 2 wins, -4.75R (EURUSD 0 of 5, -6.9R; GBPUSD 2 of 3, +2.1R). Last week (12-14 to 12-18): no trades.

## Assumptions and limitations

- Few trades (about 9 a month for both pairs), so a bad 7 weeks is within normal variation and also cannot be told apart from decay.
- Costs: stops are often 3-7 pips; one extra pip of real spread changes the result a lot. Break-even cost not computed.
- The entry model was designed on index data overlapping 2018-2022. Cumulative ICT trials: 134.
