# 12 Day-trading slots (`s60_all_rr1.5`), saved strategy card

Status: **requires further research** (Experimental). Passed its pre-registered development selection and its
one-time holdout, and an independent-vendor ETF check; not validated for live trading. Code `arbbot/ict/daytrade.py`
(engine `cem.py` / `silver_bullet.py`); frozen config `configs/ict/daytrade.json`; trades `../DAYTRADE_JOURNAL.md`.

## Rules (frozen 2026-12-15)

Markets: Nasdaq-100 and S&P 500 index CFDs, 1-minute bars, New York time.

1. Every hour from 01:00 to 16:00 NY is a slot (15 slots). Each slot's reference range is the hour before it.
2. In the slot: price sweeps the reference low (long) or high (short), then a bar closes back inside.
3. Structure shift: a close beyond the last confirmed 2-bar swing on the other side, with a displacement candle
   (body >= 1.5 x ATR(20) of 1-minute bars, body >= 70% of its range) before or at it.
4. Entry: limit at the near edge of the first fair value gap formed within 3 bars after the shift; it fills only
   if price trades through it before the slot ends.
5. Stop beyond the sweep extreme; target the opposite side of the reference range; skip if reward-to-risk < 1.5.
6. One trade per slot; positions can overlap (at most 2 open at once in the tests). Everything flat by 16:00 NY.
7. Fixed risk per trade (for example 0.5-1% of the account).

## Evidence (net of ASSUMED costs)

| Data | Period | Trades | Mean R | Total R | t |
|---|---|---|---|---|---|
| NSXUSD CFD (HistData) | development 2021-12 to 2025-11 | 697 | +0.66 | +460 | 6.0 |
| SPXUSD CFD (HistData) | development | 719 | +0.53 | +383 | 4.7 |
| NSXUSD CFD | holdout 2025-12 to 2026-11-12 | 179 | +0.95 | +170 | 4.3 |
| SPXUSD CFD | holdout | 181 | +0.90 | +163 | 4.0 |
| QQQ ETF (Twelve Data) | 2025-12 to 2026-12-15, US session only | 64 | +0.71 | +46 | 2.1 |
| SPY ETF (Twelve Data) | same | 66 | +1.52 | +100 | 3.4 |

Holdout: about 1.9 trades a day across the two indices; 11 of 12 months positive; worst drawdown -11.2R;
longest losing streak 9; average win +3.7R, average loss -1.3R; median planned reward-to-risk 3.6.
