> **VOID (2026-12-26): the results in this file came from a look-ahead bug.** The entry engine placed its limit order
> when the FVG formed, sometimes before the MSS bar that confirms the setup, so it filled trades using knowledge of a
> later breakout. On random noise it "made" about +0.9R a trade. Fixed in `arbbot/ict/silver_bullet.py`. Corrected
> results: `research/ICT/22_PROP_CHALLENGE_SEARCH/strategy.md`. Do not trade on the numbers below.

# 21. ICT Index Scalp strategy (saved; Q30_rr2.0_disp0.75_half_risk3) [Experimental]

Saved 2026-12-21 as the user's scalping strategy. Config: `configs/ict/ict_index_scalp.json`. Not forward tested.

Chosen 2026-12-21 from a pre-registered 12-candidate grid (`configs/ict/scalp_index_grid3.json`, Actions run 50875713246), at the user's request for a higher win rate than card 20 at a similar frequency. Selection rules: at least 4 trades a week, pooled win rate ≥ 55%, average win ≥ average loss, both markets t ≥ 2. Cumulative ICT trials: 231.

## Rules

The entries are card 20's, with two changes:

1. A trade is skipped if the stop is narrower than 3 spreads, measured when the order is placed.
2. The exit takes partial profit. Half the position closes halfway to the target, the stop moves to entry plus one spread, and the rest runs to the target or the time exit.

The rest is the same as card 20:

- Markets: US100 and US500.
- Windows: 30-minute slots from 08:00 to 15:30 New York time. The reference range is the previous 30 minutes.
- Entry: displacement candle body ≥ 0.75 × ATR(20).
- Target: minimum RR of 2.0 to the target.
- Time exit: 30 minutes after the slot ends.
- Costs: assumed spread of 1.5 points (US100) and 0.5 points (US500), plus one spread of slippage on stops.

## Results, net R (backtest on HistData CFD; prices real, trades simulated)

| Period | Trades | Per week | Win % | Avg win | Avg loss | Mean R | Total R | t |
|---|---|---|---|---|---|---|---|---|
| Development 2021-12 to 2024-05 (selection) | 970 | 7.4 | 60.8 | 1.67 | −1.26 | 0.52 | 507.8 | 9.51 |
| Recent 2024-06 to 2026-11 (read once) | 1088 | 8.3 | 62.1 | 1.67 | −1.22 | 0.57 | 624.5 | 10.87 |
| Five years 2021-12 to 2026-11 | 2058 | 7.9 | 61.5 | 1.67 | −1.24 | 0.55 | 1132.3 | 14.44 |
| 2026 Jan to Nov | 403 | 8.4 | 62.3 | 1.70 | −1.22 | 0.60 | 243.1 | 7.02 |
| Dec 1-18 2026 (Yahoo futures replay) | 21 | 7.5 | 52.4 | 1.65 | −1.14 | 0.32 | 6.7 | n/a |

56 of the 60 months from 2021-12 to 2026-11 were positive. Losing months: 2023-03 (−1.3R), 2023-06 (−1.1R), 2024-07 (−0.8R) and 2025-06 (−4.4R).

2026 by month (R): Jan +28.1, Feb +7.3, Mar +25.3, Apr +20.1, May +34.7, Jun +33.9, Jul +25.2, Aug +21.2, Sep +12.7, Oct +33.8, Nov +0.8, Dec 1-18 +6.7 (Yahoo).

In the December replay, US100 made −1.2R over 6 trades and US500 made +7.9R over 15 trades.

## Caveats

- The caveats of card 20 apply: spreads are assumed; the backtest (HistData CFD) and the December replay (Yahoo futures) use different feeds; the stop is checked first inside each bar; trade counts are low in March to July 2023; the strategy is not forward tested.
- This is the third index-scalping grid run on the same data. The read-once period of grid 3 had already been seen in grids 1 and 2 for this setup, so it is not a clean holdout.
- 231 cumulative trials.
