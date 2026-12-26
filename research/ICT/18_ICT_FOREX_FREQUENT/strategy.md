> **VOID (2026-12-26): the results in this file came from a look-ahead bug.** The entry engine placed its limit order
> when the FVG formed, sometimes before the MSS bar that confirms the setup, so it filled trades using knowledge of a
> later breakout. On random noise it "made" about +0.9R a trade. Fixed in `arbbot/ict/silver_bullet.py`. Corrected
> results: `research/ICT/22_PROP_CHALLENGE_SEARCH/strategy.md`. Do not trade on the numbers below.

# ICT Forex Frequent Strategy (EURUSD, GBPUSD, USDJPY, AUDUSD)

Forex round 7, pre-registered 2026-12-20 (`configs/ict/fx_grid_5m_fxcm_freq.json`, run 50622911742). Evidence label: **[Experimental]**.

## Data

FXCM public 1-minute candles (`arbbot/ict/fxcm.py`): bid and ask, so spreads are **measured** per minute, not assumed. Bid/ask mid prices, resampled to 5 minutes; the 5-minute spread is the largest 1-minute spread in the bar. UTC timestamps (weekly open 22:00 UTC winter, 21:00 summer = 17:00 New York). Weekly files lag about a week. Licence not verified; cached under data/ only.

## Rules

1. 5-minute bars. Two kinds of windows, each taking at most one trade:
   - Hourly slots 01:00-15:00 New York: reference range = previous hour; exit by 16:00.
   - London raid (range 00:00-02:00, window 02:00-05:00) and New York raid (range 00:00-08:30, window 08:30-11:00); exit by 12:00.
2. Setup: sweep of one side of the reference range with a close back inside; market structure shift with a displacement candle (body >= 1.0 x ATR(20), body/range >= 0.7) leaving an FVG.
3. Limit at the FVG near edge (fill only on trade-through). Stop beyond the sweep extreme. Target the opposite side of the range. Skip if reward/risk < 1.5.
4. Close half halfway to the target and move the stop to entry plus one spread; the rest runs to target, stop or time exit.

## Selection

Eight candidates (hourly or hourly + raids x displacement 1.0 / 1.5 ATR x full / halfway exit) on four pairs. Rule on 2021-12-01..2024-05-31 only: eligible pairs mean R > 0 and t >= 2; at least two pairs; pooled win rate >= 55%; at least 100 trades a year; highest pooled t.

## Evidence (FXCM, measured spreads, one extra spread of slippage on stop exits; net R)

| Period | Trades | Win % | Mean R | Total R | t | Avg win | Avg loss |
|---|---|---|---|---|---|---|---|
| 2021-12 to 2024-05 (selection) | 595 | 71.3 | +0.57 | +341 | 10.1 | +1.26 | -1.13 |
| 2024-06 to 2026-11 (read once) | 544 | 69.1 | +0.57 | +312 | 9.3 | +1.33 | -1.13 |

Read-once period by pair: EURUSD 127 trades 60.6% +0.45R; GBPUSD 126 trades 74.6% +0.71R; USDJPY 137 trades 72.3% +0.56R; AUDUSD 154 trades 68.8% +0.58R. About 4-5 trades a week across the four pairs.

Replay 2026-11-02 to 2026-12-11 (last published FXCM week; run 50625780156): 24 trades, 14 wins, +1.5R. Weeks: +0.9, -0.5, +1.8, +0.5, +2.1, -3.3R.

## Assumptions and limitations

- All eight candidates looked good on FXCM, unlike on HistData (rounds 1-5). FXCM and Twelve Data broadly agree (round 6); HistData is the outlier. That makes the result more believable but not proven.
- Fills: limit orders at the mid price plus half the measured spread; no queue or partial-fill modelling. 5-minute bars hide the order of moves inside a bar (stop assumed first).
- Cumulative ICT trials: 177. The read-once t of 9.3 is far above any multiple-testing hurdle, but the period was seen for related models on other feeds.
- The daily forward test needs a daily source; FXCM lags about a week, so last-week checks use Twelve Data (assumed spreads) until FXCM publishes.

## Recent days on Yahoo 1-minute FX (run 50638371365; assumed spreads; Yahoo keeps about 30 days)

2026-11-23 to 12-18: 27 trades, 18 wins (67%), +5.2R. Weeks: +2.0, +2.2, -2.2, +3.1R. Last week (12-14 to 12-18): 9 trades, 6 wins, +3.1R (AUDUSD 6 trades +2.4R, GBPUSD 2 trades -0.4R, USDJPY 1 trade +1.1R, EURUSD none).
Yahoo has about 210-230 of 288 five-minute bars a day (gaps), so it is a rough check. Overlap with FXCM (11-30 to 12-11): Yahoo +0.0R, FXCM -1.2R.

## 2026 month by month (net R, four pairs pooled)

FXCM (run 50767298077) except May-July, which FXCM does not serve (2026 weeks 18-31 return 404; weeks 2024-01, 35, 51-52 and 2025-01, 02, 29, 30 are also missing, so the 5-year results above skip those weeks). May-July from Twelve Data 5-minute (run 50768772354, assumed spreads). December: FXCM to 12-11 plus Yahoo 12-14..18.

| Month | Trades | Win% | Total R | Source |
|---|---|---|---|---|
| Jan | 21 | 81 | +11.0 | FXCM |
| Feb | 17 | 53 | -1.0 | FXCM |
| Mar | 25 | 60 | +9.0 | FXCM |
| Apr | 14 | 64 | +9.5 | FXCM |
| May | 19 | 63 | +6.6 | Twelve Data |
| Jun | 17 | 71 | +7.0 | Twelve Data |
| Jul | 21 | 67 | +6.7 | Twelve Data |
| Aug | 19 | 84 | +13.4 | FXCM |
| Sep | 27 | 78 | +20.0 | FXCM |
| Oct | 33 | 76 | +24.5 | FXCM |
| Nov | 19 | 63 | +2.7 | FXCM |
| Dec (to 18th) | 14 | 57 | +1.9 | FXCM to 11th (-1.2), Yahoo 14-18 (+3.1) |

## Prop-firm challenge replay (2026-12-21, analysis at the user's request, not a trial)

Config `configs/ict/prop_forex.json`, Actions run 50830446160. FXCM 2021-12 to 2026-11, four pairs pooled: 1,149 trades on 695 days. Worst day −8.5R, best day +11.2R, maximum drawdown 11.1R, longest run without a win 5 trades. One attempt starts each Monday; attempts overlap, so they are not independent. Rule sets are generic assumptions, not a firm's verified terms. Equity counts closed trades only; floating losses on open positions are ignored, so breaches can be understated. The data has FXCM's missing weeks.

| Rules | Risk 0.5% pass | Risk 1% pass | Risk 2% pass |
|---|---|---|---|
| 2-step 10%/5%, daily 5%, max 10% | 100% (median 32 days) | 97.8% (18) | 77.7% (11) |
| 2-step 8%/5%, daily 5%, max 10%, best day ≤ 40% | 100% (35) | 96.9% (27) | 65.8% (20.5) |
| 1-step 10%, daily 3%, trailing 6%, best day ≤ 30% | 97.8% (23) | 80.3% (17) | 42.4% (11) |

Most failures are daily-loss breaches.
