> **VOID (2026-12-26): the results in this file came from a look-ahead bug.** The entry engine placed its limit order
> when the FVG formed, sometimes before the MSS bar that confirms the setup, so it filled trades using knowledge of a
> later breakout. On random noise it "made" about +0.9R a trade. Fixed in `arbbot/ict/silver_bullet.py`. Corrected
> results: `research/ICT/22_PROP_CHALLENGE_SEARCH/strategy.md`. Do not trade on the numbers below.

# ICT Forex Session Raid 5-Minute Strategy (GBPUSD, USDJPY)

Forex round 6, pre-registered 2026-12-20 (`configs/ict/fx_grid_5m_td.json`, run 50560185111). Evidence label: **[Experimental]**; assumed spreads.

## What the losses taught (rounds 1-5)

1. One-minute stops are only a few pips, so costs turn small edges into losses (average loss about -1.7R). Move to 5-minute structure.
2. No setup feature (bias, premium/discount, OB, AMD, weekday, kill zone) separated losing trades on every pair (round 4).
3. HistData and Twelve Data bars give different setups: on 2026-11-02..13 the same rules gave 0 trades on HistData and 5 on Twelve Data. A backtest must use the same feed as the replay and forward test. Rounds 1-5 used HistData; round 6 uses Twelve Data for everything.

## Rules

1. Bars: 5-minute, Twelve Data.
2. London raid: reference range 00:00-02:00 New York; trade window 02:00-05:00.
3. New York raid: reference range 00:00-08:30 New York (midnight open to the 8:30 open); trade window 08:30-11:00.
4. In a window: sweep of one side of the range with a close back inside, then a market structure shift with a displacement candle (body >= 1.5 x ATR(20), body/range >= 0.7) that leaves an FVG.
5. Limit at the FVG near edge (fills only on trade-through). Stop beyond the sweep extreme. Target the opposite side of the range. Skip if reward/risk < 1.5. Full position to target.
6. Flat by 12:00 New York. One trade per window.
7. Pairs: GBPUSD and USDJPY (the only pairs with mean R > 0 and t >= 2 in the selection period).

Config: `configs/ict/forex_raid_5m.json`.

## Selection

12 candidates (hourly / London+NY raid / London+midnight-8:30 raid x RR 1.5/2.0 x full/halfway) on EURUSD, GBPUSD, USDJPY, AUDUSD. Selection on 2021-12-01..2024-05-31 only: eligible pairs mean R > 0 and t >= 2, at least two pairs, pooled win rate >= 55%, highest pooled t.

## Evidence (Twelve Data 5-minute; spreads GBPUSD 1.5 pips, USDJPY 1.2 pips, plus one spread stop slippage; net R)

| Period | Trades | Win % | Mean R | Total R | t | Avg win | Avg loss |
|---|---|---|---|---|---|---|---|
| 2021-12 to 2024-05 (selection) | 66 | 71.2 | +1.04 | +68 | 4.0 | +1.99 | -1.33 |
| 2024-06 to 2026-11 (read once) | 84 | 66.7 | +1.13 | +95 | 5.2 | +2.32 | -1.26 |
| 2021-12 to 2026-11 | 150 | 68.7 | +1.09 | +163 | 6.5 | +2.17 | -1.29 |

By year (trades / win% / total R):

| Year | 2022 | 2023 | 2024 | 2025 | 2026 (to Nov) |
|---|---|---|---|---|---|
| GBPUSD | 20 / 75.0 / +26.7 | 10 / 60.0 / +9.8 | 6 / 66.7 / +10.3 | 21 / 76.2 / +26.9 | 13 / 61.5 / +7.2 |
| USDJPY | 16 / 81.2 / +18.4 | 13 / 69.2 / +8.6 | 12 / 33.3 / -1.7 | 20 / 75.0 / +36.3 | 18 / 66.7 / +19.9 |

Replay 2026-11-02..12-18 (run 50565204081, all 70 pair-days present): 4 trades, 3 wins, +2.23R. Last week (12-14..12-18): no setups.

## Assumptions and limitations

- Very few trades: about 15 a year per pair, 2-3 a month in total. Long flat spells are normal; a few trades decide a year.
- Spreads assumed; real spreads at 02:00 New York (Asia/London handover) can be wider. Break-even cost not computed.
- 5-minute bars hide the order of moves inside a bar; the engine assumes the stop first (conservative).
- November 2026 is inside the "recent" period and the replay.
- Cumulative ICT trials: 169. With that many tries, some good results are expected by luck; the t of 5.2 on the read-once period is the main defence. The forward test is the only clean evidence.
