> **VOID (2026-12-26): the results in this file came from a look-ahead bug.** The entry engine placed its limit order
> when the FVG formed, sometimes before the MSS bar that confirms the setup, so it filled trades using knowledge of a
> later breakout. On random noise it "made" about +0.9R a trade. Fixed in `arbbot/ict/silver_bullet.py`. Corrected
> results: `research/ICT/22_PROP_CHALLENGE_SEARCH/strategy.md`. Do not trade on the numbers below.

# 19. ICT Index Scalp (Q15_rr1.5_disp1.0_half) [Experimental]

Chosen 2026-12-21 from a pre-registered 24-candidate grid (`configs/ict/scalp_index_grid.json`, Actions run 50854794853). Cumulative ICT trials: 201. Survivorship is not an issue (two index CFDs), but costs are assumed, not measured.

## Rules

- Markets: US100 and US500. Backtest data: HistData CFD one-minute bars. Replay data: Yahoo NQ=F and ES=F futures.
- Windows (New York time), one trade per window per market: 15-minute slots starting 09:45, 10:00 … 11:30 and 13:45, 14:00 … 15:30. The reference range is the 15 minutes before the slot. The exit is 30 minutes after the slot ends, capped at 16:00.
- Entry: a sweep of the reference range with a close back inside, then an MSS, then a displacement candle with body ≥ 1.0 × ATR(20) and body/range ≥ 0.7. Enter with a limit order at the near edge of the FVG. The stop goes beyond the sweep extreme. The target is the opposite side of the range, with a minimum RR of 1.5.
- Exit: close half halfway to the target and move the stop to entry plus one spread; the rest runs to the target or the time exit.
- Costs: assumed spread of 1.5 points (US100) and 0.5 points (US500), paid in and out, plus one spread of slippage on stops.

## Results, net R (backtest; prices real, trades simulated)

| Period | Trades | Per week | Win % | Mean R | Total R | t |
|---|---|---|---|---|---|---|
| Development 2021-12 to 2024-05 (selection) | 303 | 2.3 | 75.6 | 0.57 | 172.7 | 7.29 |
| Recent 2024-06 to 2026-11 (read once) | 321 | 2.5 | 66.7 | 0.42 | 136.2 | 5.0 |
| Five years 2021-12 to 2026-11 | 624 | 2.4 | 71.0 | 0.50 | 309.0 | 8.55 |
| 2026 Jan to Nov | 120 | 2.5 | 67.5 | 0.35 | 41.5 | 2.86 |
| Dec 1-18 2026 (Yahoo futures replay) | 5 | 1.8 | 80 | 1.44 | 7.2 | n/a |

50 of the 60 months from 2021-12 to 2026-11 were positive. Losing months: 2022-06, 2023-09, 2023-10, 2023-12, 2024-05, 2024-06, 2024-09, 2024-12 (−7.4R, the worst), 2025-01 and 2026-11. The full monthly table is in the run log.

2026 by month (R): Jan +9.1, Feb +2.2, Mar +8.3, Apr +4.3, May +5.1, Jun +1.4, Jul +4.9, Aug +2.6, Sep +4.2, Oct +1.5, Nov −2.3, Dec 1-18 +7.2 (Yahoo).

The edge is weaker recently. US500 in 2026 made only +5.5R over 51 trades. Average win is about +1.2R and average loss about −1.3R; the strategy depends on its high win rate.

## Caveats

- The data feed differs between periods: HistData CFD for the backtest and Yahoo futures for December (lesson from cards 16-17: feeds can give different setups).
- Spreads are assumed. One-minute scalping is sensitive to them.
- The stop is checked first inside each bar.
- The selection used 201 cumulative trials, so the development numbers are optimistic. The read-once recent period is the fairer guide.
- Not forward tested.
