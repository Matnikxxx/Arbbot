> **VOID (2026-12-26): the results in this file came from a look-ahead bug.** The entry engine placed its limit order
> when the FVG formed, sometimes before the MSS bar that confirms the setup, so it filled trades using knowledge of a
> later breakout. On random noise it "made" about +0.9R a trade. Fixed in `arbbot/ict/silver_bullet.py`. Corrected
> results: `research/ICT/22_PROP_CHALLENGE_SEARCH/strategy.md`. Do not trade on the numbers below.

# ICT Forex Strategy (EURUSD, GBPUSD)

Found 2026-12-19 in a two-round pre-registered search. Evidence label: **[Experimental]**. Spreads are assumed; nothing here shows profit on real broker fills.

## Rules

1. Entries: the frozen hourly sweep / market-structure-shift / FVG model `s60_all_rr1.5` (card 12): previous hour is the reference range, sweep and close back inside, MSS with displacement, limit at the FVG near edge, stop beyond the sweep extreme, target the opposite side of the range, minimum reward/risk 1.5, one trade per slot.
2. Forex kill zones (ICT 2022 mentorship, Ep 8): take a trade only if it fills 02:00-05:00 or 07:00-10:00 New York time.
3. Exit: close half halfway to the target, move the stop to entry plus one spread, rest to the target. Flat by 16:00 New York.
4. Pairs: EURUSD and GBPUSD only. USDJPY and AUDUSD failed 2018-2022.

Configs: search round 1 `configs/ict/winrate_fx.json` (run 50516987514), round 2 `configs/ict/ict_filters_fx.json` (run 50518961089), replay `configs/ict/forward_fx.json`.

## How it was chosen

- Round 1: four exits on four pairs; rule required a positive edge (t >= 2) on every pair in 2018-2022. None passed (USDJPY and AUDUSD failed).
- Round 2: kept the two pairs where the halfway exit passed 2018-2022; tested four filters (forex kill zones, EUR/GBP SMT, daily bias, stop at least 10 spreads). Only kill zones passed the rule (higher win rate and removed trades worse, on both pairs, in 2018-2022).
- HistData FX timestamps checked: the 08:30 US-data spike and the ~17:00 rollover sit at the same New York time in winter and summer.

## Evidence (HistData CFD, assumed spreads 1.0 / 1.5 pips plus one spread slippage on stops; net R)

| Pair | 2018-2022 win% / mean R / t | 2023-2026-11 win% / mean R / t (read once) | 2021-12 to 2026-11 trades / win% / total R |
|---|---|---|---|
| EURUSD | 64.9 / +0.42 / 5.0 | 60.2 / +0.25 / 2.2 | 435 / 60.5 / +112R |
| GBPUSD | 62.0 / +0.36 / 3.7 | 61.9 / +0.30 / 2.7 | 472 / 60.2 / +147R |

By year (win% / total R):

| Year | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 (to Nov) |
|---|---|---|---|---|---|---|---|---|---|
| EURUSD | 62.5 / +42.8 | 67.7 / +39.0 | 59.1 / +27.3 | 71.5 / +78.1 | 62.7 / +29.4 | 58.0 / +5.0 | 58.7 / -7.7 | 65.9 / +71.1 | 58.1 / +18.8 |
| GBPUSD | 68.9 / +36.1 | 62.2 / +36.8 | 59.3 / +44.0 | 64.3 / +40.4 | 53.3 / +25.2 | 68.1 / +31.6 | 51.4 / +6.9 | 61.1 / +16.3 | 69.5 / +53.6 |

Average win about +1.55R, average loss about -1.75R (losses exceed 1R because of spread and stop slippage; the stops are small in pips).

## Assumptions and limitations

- Costs dominate: a typical stop is only a few pips, so one pip of extra real spread removes much of the edge. Break-even cost was not computed.
- 2023-2026 is a weaker period (t 2.2 and 2.7) than 2018-2022; 2024 was flat to negative.
- The adopted filter and the pair choice were selected on 2018-2022, but the entry model itself was designed on index data that overlaps those years.
- Cumulative ICT trials after this search: 126.

## Replay 2026-11-02 to 2026-12-18 (Twelve Data 1-minute, all 35 days present; run 50518963090, kill-zone rule applied to the fills)

EURUSD 5 trades, 2 wins, -3.35R. GBPUSD 12 trades, 8 wins, +4.01R. Total 17 trades, 59% wins, +0.66R. Last week (12-14 to 12-18): 2 trades (GBPUSD), 1 win, -0.51R.
