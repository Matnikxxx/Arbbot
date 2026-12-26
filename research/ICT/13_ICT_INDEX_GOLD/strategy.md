> **VOID (2026-12-26): the results in this file came from a look-ahead bug.** The entry engine placed its limit order
> when the FVG formed, sometimes before the MSS bar that confirms the setup, so it filled trades using knowledge of a
> later breakout. On random noise it "made" about +0.9R a trade. Fixed in `arbbot/ict/silver_bullet.py`. Corrected
> results: `research/ICT/22_PROP_CHALLENGE_SEARCH/strategy.md`. Do not trade on the numbers below.

# ICT Index and Gold Strategy

Saved 2026-12-19 at the user's request. Evidence label: **[Experimental]**. Nothing here shows the strategy is profitable on real broker fills; spreads are assumed, and most data was seen during development.

## Rules

Entries are the frozen day-trading model `s60_all_rr1.5` (card `12_DAY_TRADING_SLOTS`, config `configs/ict/daytrade.json`):

1. Every New York hour from 01:00 to 15:00 is a slot. The reference range is the previous hour's high and low.
2. In the slot, wait for a sweep of one side of the reference range with a close back inside.
3. Wait for a market structure shift: a close beyond the last confirmed 2-bar swing, with a displacement candle (body at least 1.5 x ATR(20), body/range at least 0.7) that leaves a fair value gap.
4. Place a limit order at the FVG near edge. It fills only if price trades through it.
5. Stop beyond the sweep extreme. Target: the opposite side of the reference range. Skip if reward/risk is below 1.5.
6. One trade per slot. Flat by 16:00 New York.

Exit management (the change from card 12, from the SMC guide's 50% take-profit rule):

7. When price reaches halfway to the target, close half. Move the stop to entry plus one spread.
8. The rest runs to the target, the breakeven stop, or the 16:00 time exit.

Conservative path rule: the stop is checked first in every bar; if the halfway level and the new stop are hit in the same bar, the remainder exits at breakeven.

## Markets and data

| Market | Forward and recent data | Assumed spread |
|---|---|---|
| US100 | NQ=F futures, Yahoo 1-minute (about 30 days kept) | 0.5 |
| US500 | ES=F futures, Yahoo | 0.25 |
| US30 | DIA ETF, Twelve Data, US hours only (09:30-16:00, so 10:00-15:00 slots); chosen 2026-12-19 after YM=F lost in the Nov-Dec check | 0.01 |
| Gold | XAU/USD, Twelve Data 1-minute | 0.35 |

Config: `configs/ict/ict_index_gold.json`. Daily replay: `python -m arbbot.ict.forward signals --date YYYY-MM-DD --config configs/ict/ict_index_gold.json` (or the `ict-forward` workflow).

## Evidence so far (net R, assumed spreads)

Five-year study (HistData CFD bars, `configs/ict/winrate.json`, run 50480322376). The rule pre-registered for that study did not select this exit, because gold failed in 2018-2022.

| Market | 2018-2022 win% / mean R / t | 2023-2026-11 win% / mean R / t |
|---|---|---|
| US100 (NSXUSD) | 58.5 / +0.29 / 4.6 | 59.1 / +0.60 / 7.3 |
| US500 (SPXUSD) | 56.2 / +0.26 / 3.7 | 59.6 / +0.40 / 4.9 |
| Gold (XAUUSD) | 52.4 / -0.16 / -2.4 | 60.8 / +0.33 / 4.7 |

Replays and the US30 check are in `research/ICT/DAYTRADE_JOURNAL.md`.

## Assumptions and limitations

- Spreads are assumed constants, not measured; real costs in fast markets are larger.
- Win rate counts a trade with net R > 0; breakeven exits count as losses (they lose the costs).
- The 2023-2026 period was already seen for these entries, so it is not a clean out-of-sample test. Only forward results are clean.
- No point-in-time issues (single instruments), but CFD, futures and ETF prices differ from each other.
- Cumulative ICT trials: 117. Treat any single good period with that count in mind.
- Mentorship, SMT, AMD and kill-zone filters were tested and not adopted (journal, 2026-12-19).

### Gold by year (HistData XAUUSD, run 50480322376)

| Year | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 (to Nov) |
|---|---|---|---|---|---|---|---|---|---|
| Win % | 45.3 | 45.6 | 54.4 | 52.8 | 65.8 | 51.1 | 62.3 | 60.4 | 68.8 |
| Total R | -137.5 | -125.8 | +35.8 | -45.5 | +80.2 | -42.1 | +55.4 | +96.7 | +145.1 |

### US30 by year (DIA ETF via Twelve Data, US session only, assumed spread 1 cent; run 50508617207)

HistData has no Dow series, so the ETF is the proxy. Its tiny assumed spread makes R look better than a CFD or futures account would.

| Year | 2021 (Dec) | 2022 | 2023 | 2024 | 2025 | 2026 (to Nov) | All |
|---|---|---|---|---|---|---|---|
| Trades | 18 | 82 | 97 | 66 | 73 | 69 | 397 |
| Win % | 61.1 | 57.3 | 56.7 | 54.5 | 50.7 | 56.5 | 55.4 |
| Total R | +23.3 | +79.7 | +79.2 | +65.9 | +91.5 | +45.3 | +373.0 (t 7.4) |

## Prop-firm challenge replay (2026-12-21, analysis at the user's request, not a trial)

Config `configs/ict/prop_index_gold.json`, Actions run 50830452117. 2021-12 to 2026-11, pooled: US100 (NSXUSD), US500 (SPXUSD) and gold (XAUUSD) from HistData, plus DIA from Twelve Data. That is 3,258 trades on 1,174 days. Worst day −9.0R, best day +27.7R, maximum drawdown 21.8R, longest run without a win 8 trades. US100 and US500 often lose on the same day. The method and caveats are the same as card 18's replay: generic assumed rules, overlapping Monday starts, closed-trade equity only, assumed spreads.

| Rules | Risk 0.5% pass | Risk 1% pass | Risk 2% pass |
|---|---|---|---|
| 2-step 10%/5%, daily 5%, max 10% | 96.9% (median 23 days) | 64.1% (11) | 24.3% (8) |
| 2-step 8%/5%, daily 5%, max 10%, best day ≤ 40% | 98.5% (35) | 47.1% (23) | 8.4% (13) |
| 1-step 10%, daily 3%, trailing 6%, best day ≤ 30% | 66.3% (20) | 24.4% (11) | 3.8% (9) |

Most failures are daily-loss breaches. With all four markets traded, only 0.5% risk is workable.
