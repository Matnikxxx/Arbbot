> **VOID (2026-12-26): the results in this file came from a look-ahead bug.** The entry engine placed its limit order
> when the FVG formed, sometimes before the MSS bar that confirms the setup, so it filled trades using knowledge of a
> later breakout. On random noise it "made" about +0.9R a trade. Fixed in `arbbot/ict/silver_bullet.py`. Corrected
> results: `research/ICT/22_PROP_CHALLENGE_SEARCH/strategy.md`. Do not trade on the numbers below.

# 20. ICT Index Scalp RR2 (Q30_rr2.0_disp0.75_base) [Experimental]

Chosen 2026-12-21 from a pre-registered 18-candidate grid (`configs/ict/scalp_index_grid2.json`, Actions run 50858321224). The grid was run because the user asked for more trades a week and no reliance on a high win rate. The selection rule required at least 4 pooled trades a week and an average win of at least 1.5 times the average loss. Cumulative ICT trials: 219.

## Rules

- Markets: US100 and US500 on one-minute bars. Backtest data: HistData CFD. Replay data: Yahoo NQ=F and ES=F futures.
- Windows: one trade per window per market, in 30-minute slots from 08:00 to 15:30 New York time. The reference range is the previous 30 minutes. The exit is 30 minutes after the slot ends, capped at 16:00.
- Entry: a sweep of the reference range with a close back inside, then an MSS, then a displacement candle with body ≥ 0.75 × ATR(20) and body/range ≥ 0.7. Enter with a limit order at the near edge of the FVG.
- Stop and target: the stop goes beyond the sweep extreme. The target is the opposite side of the range, and the trade is taken only if the planned RR is at least 2.0. The full position runs to the target, the stop or the time exit, with no partial close.
- Costs: assumed spread of 1.5 points (US100) and 0.5 points (US500), paid in and out, plus one spread of slippage on stops.

## Results, net R (backtest; prices real, trades simulated)

| Period | Trades | Per week | Win % | Avg win | Avg loss | Mean R | Total R | t |
|---|---|---|---|---|---|---|---|---|
| Development 2021-12 to 2024-05 (selection) | 1067 | 8.2 | 46.2 | 2.75 | −1.44 | 0.49 | 525 | 4.57 |
| Recent 2024-06 to 2026-11 (read once) | 1184 | 9.1 | 45.7 | 2.84 | −1.28 | 0.60 | 711 | 8.78 |
| Five years 2021-12 to 2026-11 | 2251 | 8.6 | 45.9 | 2.79 | −1.36 | 0.55 | 1236 | 8.8 |
| 2026 Jan to Nov | 421 | 8.8 | 46.6 | 2.88 | −1.25 | 0.68 | 284.6 | 5.89 |
| Dec 1-18 2026 (Yahoo futures replay) | 20 | 7.1 | 40 | 2.84 | −1.15 | 0.45 | 8.9 | n/a |

51 of the 60 months from 2021-12 to 2026-11 were positive. Losing months: 2023-01, 2023-03, 2023-11, 2024-02, 2024-06, 2025-06, 2025-07, 2025-09 and 2026-11.

The 2024-02 result (−48.9R) is driven by one US500 trade on 2024-02-19, a US holiday. Its stop was 0.012 points against a 0.5-point spread, giving −84.3R. A broker would not accept that stop. The trade is kept in all figures; without it the month would be +35.4R. A minimum-stop rule would fix this, but it would be a new trial and has not been tested.

2026 by month (R): Jan +42.2, Feb +15.1, Mar +23.5, Apr +26.9, May +28.5, Jun +40.5, Jul +26.8, Aug +33.9, Sep +11.3, Oct +36.4, Nov −0.4, Dec 1-18 +8.9 (Yahoo).

In the Yahoo replay for Nov 23-30 there were 8 trades for +2.8R. In the Dec 1-18 replay, US100 made −1.5R over 7 trades and US500 made +10.4R over 13.

## Caveats

- Most of the edge is in the size of the wins. Wins average about +2.8R, and some exit at the time limit beyond the planned target RR, so a few large winners matter.
- Losing streaks are normal at a 46% win rate.
- Spreads are assumed, and one-minute scalping is sensitive to them. Small stops make costs large in R terms (a −1.2R or −2.3R loss when the stop is only a few spreads wide).
- Trade counts are low in March to July 2023 (6-19 a month), probably HistData coverage; not checked.
- The data feed differs between periods: HistData CFD for the backtest and Yahoo futures for December.
- The stop is checked first inside each bar.
- 219 cumulative trials. Not forward tested.
