> **Correction (2026-12-26):** the *strict* Silver Bullet results here are void (look-ahead bug, see
> `22_PROP_CHALLENGE_SEARCH/strategy.md`). The AMD and *simple* Silver Bullet results do not use the faulty code path.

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

## Run 3: Complete Entry Model (CEM), 2021-12 to 2026-11, NSXUSD and SPXUSD

The ICT course's six-step model (context, kill zone, sweep, structure shift on displacement, FVG entry,
stop beyond the sweep, target the opposing liquidity, RR >= 2) on the strict Silver Bullet engine in three
kill-zone hours (London 03-04, NY AM 10-11, NY PM 14-15), with every trade journaled against the course's
context checks: daily-structure bias, premium/discount of the previous day's range, OB+FVG overlap,
RR >= 3, AMD (London sweep of the Asia range), and a daily loss stop. Code `arbbot/ict/cem.py`, config
`configs/ict/cem.json`. 10 new trials; cumulative ICT trials 24.

**Learning from losses (development 2021-12 to 2025-11 only).** Pre-registered rule: keep a filter only
if the trades it removes lost money on both indices. Result: the course's context filters (bias,
premium/discount, OB overlap, RR >= 3, AMD) and dropping any single window all removed trades that were
profitable on average (mean +0.03R to +1.69R). Only "stop after a losing trade that day" removed losing
trades (3 trades). Lesson: in this data the losses are not explained by missing context checks; most
losses passed or failed the checks at about the same rate as wins. That rule was frozen, then the holdout
was run once.

| Market | Development (in-sample for the rule) | Holdout 2025-12-01 to 2026-11-12 (read once) |
|---|---|---|
| NSXUSD | 107 trades, +0.58R, total +61.8R, t 2.39, max DD -6.7R | 35 trades, +0.88R, total +30.6R, t 2.02, max DD -9.1R |
| SPXUSD | 103 trades, +0.97R, total +99.8R, t 3.22, max DD -11.6R | 30 trades, +1.48R, total +44.3R, t 3.86, max DD -4.4R |

Holdout: every month positive on the two indices combined; 30 targets, 29 stops, 6 time exits. The edge
survives up to about 6x (NSX) and 8x (SPX) the assumed cost on the holdout, about 4x on development.
Longest losing streak 7 trades on each index over the five years.

Limits: the base Silver Bullet trades of 2021-2025 had been seen in runs 1-2, so only the holdout is
clean; one year of holdout (65 trades); costs assumed; one broker feed; NSX and SPX are correlated;
fills assume trade-through and no latency; the filters are applied after the engine picks a trade (a
filtered setup is not replaced). Status: requires further research. Journal: `CEM_JOURNAL.md`.

## Run 4: day-trading search (CEM sequence in every slot), 2021-12 to 2026-11

Pre-registered grid of 8 candidates (slot 60 or 30 min x kill-zone hours or all hours 01-16 NY x minimum RR
1.5 or 2), each with the learn-from-losses rule; selection on development only (>= 150 trades/yr, mean R > 0,
break-even cost >= 2x, t >= 3 on both indices; highest minimum t wins). 80 new trials; cumulative ICT 104.

- Development: all 8 candidates were profitable net of assumed costs on both indices (t 3.9 to 7.2). Two passed
  every criterion; `s60_all_rr1.5` won (minimum t 4.69). No loss filter was kept.
- Holdout (read once): NSXUSD 179 trades, +0.95R, +170R, t 4.3; SPXUSD 181 trades, +0.90R, +163R, t 4.0;
  pooled 360 trades, +0.93R, t 5.9. Pre-registered success test passed.
- Independent vendor: QQQ and SPY 1-minute bars from Twelve Data over the same year (US session slots only):
  QQQ 64 trades +0.71R (t 2.1), SPY 66 trades +1.52R (t 3.4).
- Fix found during this run: the CEM daily-loss flag could see a loss not yet closed at the next fill
  (look-ahead). Fixed in `cem.no_prior_loss`; it changed no CEM holdout trade.

Limits: costs assumed (break-even about 3.8-6.5x on the CFD holdout); the holdout year had already been read for
the CEM, whose trades are a subset of these; 104 trials in total; fills assume trade-through with no queue or
latency, which matters more for many short-stop trades; one CFD vendor plus one ETF vendor; no live or paper
record yet. Status: requires further research. Card: `12_DAY_TRADING_SLOTS/strategy.md`.

## Run 5: frozen day-trading strategy on gold and the Dow (run 49771865783)

Rules unchanged (`configs/ict/daytrade_gold_dow.json`); +2 trials, cumulative ICT 106. HistData has no Dow series,
so the Dow uses the DIA ETF (Twelve Data, US session only, 11:00-16:00 slots). Gold: HistData XAUUSD CFD,
assumed spread 0.35 USD; its timestamp convention was not probed (assumed NY local like NSXUSD).

| Market | Dev 2021-12 to 2025-11 | Holdout 2025-12 to 2026-11 | 2026-10-01 to 11-13 |
|---|---|---|---|
| XAUUSD | 809 trades, +0.34R, +276R, t 3.6, max DD -64.8R, break-even cost 1.6x | 198, +0.97R, +192R, t 5.0, DD -10.6R | 30, +12.9R, DD -9.7R |
| DIA | 326, +1.18R, +384R, t 5.9, DD -8.9R | 71, +0.43R, +31R, t 1.5, DD -10.9R | 11, +9.7R, DD -2.2R |

Gold is profitable but fragile on development: a -65R drawdown and an edge that disappears at 1.6x the assumed
spread. DIA holdout is positive but not significant (t 1.5).
