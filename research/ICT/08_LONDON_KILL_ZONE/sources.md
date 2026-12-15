# London Kill Zone: sources

| Claim | Source(s) | Label |
|---|---|---|
| London killzone 02:00-05:00 NY (most sources); 01:00-05:00 in one | W23, W25; R2 `concepts/ict/time_and_price/killzones/killzones.md` | B→A, C→A |
| 03:00-05:00 ET | R5 `docs/BACKTEST-RESULTS-LOG.md` (2022 model description) | C |
| GMT 06:00-10:00, ideal 07:00-09:00 | R2 killzones spec, citing the 2020 notes | C, from notes |
| Fixed UTC 07:00-10:00 | R6 `ict_bot/ict/killzones.py:7` | C |
| Zero London-killzone trades on NQ 2022-2025 under R2's model | R2 analysis file, finding 6 | C (their own result) |
| Intraday volatility periodicity in FX | E3 | E (general, not ICT) |

## 19. GitHub implementations

- R2 (DST-safe NY masks; `killzones.py` notes "never pass hardcoded UTC offsets").
- R5.
- R6 (fixed UTC).
- R3 (converts NY windows to UTC per date, `strategies/silver_bullet.py:54-62`).

## 20. TradingView implementations

- LuxAlgo "ICT Killzones" indicator (W25).
- TradingView `ideas/london-killzone` tag.

Not read.

## Open items

- The ICT original window definition and how it changed between the FX-era and 2022 teaching.
