# ICT test results (2026-12-15)

Experimental. HistData one-minute CFD bars, one broker feed, licence not verified. HistData has no
ask prices, so every cost below uses an **assumed** constant spread (NSXUSD 1.5 points, SPXUSD 0.5
points) plus one spread of slippage on stops. Net R includes those costs. Reproduce with the
`ict-research` workflow and the named config. Cumulative trial count: 14.

## Data check

HistData is commonly described as fixed EST, but these files use New York local time with DST: under
fixed EST the 09:30 open spike sat at 10:30 NY in summer. Fixed in `arbbot/ict/histdata.py` before the
results below (a data correction; trials unchanged). After the fix the session break is at
16:15-16:18 NY in both seasons for all files. The NSXUSD open spike is at 09:30. For SPXUSD the largest
08:00-11:00 move is at 08:30 (US data releases), which is consistent with the same clock.

## Run 1: `configs/ict/default.json`, NSXUSD 2020-2025 (8 trials)

- AMD (both trials): no significant effect in any period (best test p = 0.27).
- Simple Silver Bullet (3 trials): net negative in every test period. Rejected.
- Strict Silver Bullet, test 2024-01 to 2025-11 (net R): AM +0.64 (n 13, t 0.90), London +0.77
  (n 15, t 1.40), PM +0.50 (n 21, t 0.89). Not significant.

## Run 2: holdout, strict trials only, parameters unchanged, data never seen before

| Trial | NSXUSD 2010-11 to 2019 | SPXUSD 2010-11 to 2025-11 |
|---|---|---|
| sb_am_strict | n 85, +1.10R, t 3.43, CI [0.47, 1.73], break-even 2.7x cost | n 153, +1.01R, t 4.05, CI [0.52, 1.49], break-even 3.3x cost |
| sb_london_strict | n 123, -0.77R, t -2.96 | n 104, +0.71R, t 2.68 |
| sb_pm_strict | n 125, -0.39R, t -1.59 | n 153, +0.06R, t 0.25 |

Coin-flip baseline (same geometry, random direction) for sb_am_strict, mean gross R: 0.52 (NSX) and
0.34 (SPX), against 1.73 and 1.45 for the rule. sb_am_strict is positive for both long and short trades,
and in 8 of 9 NSX years and 13 of 16 SPX years.

## Reading

- Only **sb_am_strict** (10:00-11:00 NY window, sweep of the 09:00-10:00 range, MSS, FVG entry, target
  the opposite side of the range) survives: positive in train, validation and test on NSX 2020-2025, and
  t > 3 on both holdouts. It clears a t > 3 hurdle for 14 trials.
- London and PM are unstable across markets: the same rule wins on one index and loses on the other.
  Not tradable.
- Limits: costs are assumed, not measured; one broker feed; NSX and SPX are highly correlated, so the
  two holdouts are not independent; about 9 trades a year; fills assume a limit fills only on
  trade-through, with no queue or latency model. The break-even cost multiple of about 3 means the
  result is sensitive to the real spread and slippage at 10:00-11:00.
- Status: **requires further research**, not a validated strategy. Next evidence needed: measured
  bid/ask costs (a second data source) and forward paper observation without orders.
