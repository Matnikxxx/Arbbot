> **VOID (2026-12-26): the results in this file came from a look-ahead bug.** The entry engine placed its limit order
> when the FVG formed, sometimes before the MSS bar that confirms the setup, so it filled trades using knowledge of a
> later breakout. On random noise it "made" about +0.9R a trade. Fixed in `arbbot/ict/silver_bullet.py`. Corrected
> results: `research/ICT/22_PROP_CHALLENGE_SEARCH/strategy.md`. Do not trade on the numbers below.

# ICT Forex 5-Minute Strategy (EURUSD, GBPUSD, USDJPY, AUDUSD)

Forex round 5, pre-registered 2026-12-19 (`configs/ict/fx_grid_5m.json`, run 50550536715). Evidence label: **[Experimental]**; assumed spreads.

## How it was found (learning from losses)

- Rounds 1-3 (1-minute bars): edges were small and cost-sensitive; average loss about -1.7R because stops were only a few pips.
- Round 4 (learn from losses, run 50549295654): no pre-trade feature (bias, premium/discount, OB overlap, AMD, weekday, kill zone, RR) separated losing trades on every pair. Losses on USDCHF, USDCAD and AUDUSD sat in tight-stop trades where costs dominate. Lesson: the problem is the scale of the structure, not a missing filter.
- Round 5: the same ICT model on 5-minute bars (ICT's own entry timeframe in the Silver Bullet and mentorship notes). Twelve candidates; chosen on 2018-2022 only by the round 3 rule (eligible pairs mean R > 0 and t >= 2, at least two pairs, pooled win rate >= 55%, highest pooled t).

## Rules

1. Bars: 5-minute (built from 1-minute bars, left-labelled).
2. Every New York hour from 01:00 to 15:00 is a slot; the reference range is the previous hour's high and low.
3. In the slot, a sweep of one side with a close back inside, then a market structure shift with a displacement candle (body >= 1.5 x ATR(20), body/range >= 0.7) that leaves an FVG.
4. Limit at the FVG near edge, filled only on trade-through. Stop beyond the sweep extreme. Target the opposite side of the reference range. Skip if reward/risk < 1.5.
5. Full position to target, stop, or the 16:00 New York time exit. One trade per slot.

Config: `configs/ict/forex_5m.json` (Twelve Data replay).

## Evidence (HistData CFD; spreads 1.0-1.5 pips plus one spread stop slippage; net R; four pairs pooled)

| Period | Trades | Win % | Mean R | Total R | t | Avg win | Avg loss |
|---|---|---|---|---|---|---|---|
| 2018-2022 (selection) | 251 | 68.1 | +0.83 | +207 | 7.3 | +1.94 | -1.55 |
| 2023-2026-11 (read once) | 157 | 68.2 | +0.85 | +134 | 5.9 | +2.00 | -1.59 |
| 2021-12 to 2026-11 | 205 | 67.3 | +0.80 | +163 | 6.3 | | |

By pair, 2023-2026-11: EURUSD 38 trades 44.7% +0.03R mean (weak); GBPUSD 43 trades 76.7% +1.11R; USDJPY 36 trades 77.8% +1.33R; AUDUSD 40 trades 72.5% +0.93R.

## Assumptions and limitations

- Few trades: about 12 a year per pair, so yearly results swing a lot.
- 5-minute bars hide the order of moves inside a bar; the engine assumes the stop is hit first and checks only the stop on the fill bar (conservative).
- Assumed spreads; break-even cost not computed.
- EURUSD was eligible on 2018-2022 but has been flat since 2023; it stays in because the pre-registered rule kept it.
- 2023-2026 was looked at for the 1-minute versions of this model, so it is not fully unseen. Cumulative ICT trials: 157.
