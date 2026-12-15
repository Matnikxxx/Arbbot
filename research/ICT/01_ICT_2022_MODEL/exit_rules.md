# ICT 2022 Model: exit rules

## 11. Stop-loss rules

| Rule | Source |
|---|---|
| Beyond the sweep extreme (wick), plus a buffer | B→A; R1 (± 1 tick); R2 (`stop_mode: wick`) |
| Capped at a maximum distance; trades exceeding it are skipped or the stop is capped | R2 `max_stop_pts` = 20 for NQ. The R2 analysis itself found 20 too tight for 2023-2025 volatility. |
| ATR-based or fixed alternatives | R2 `stop_mode: atr / fixed` (D-type variants, not ICT) |

## 12. Take-profit rules

| Rule | Source |
|---|---|
| The nearest live opposing pool (PDH/PDL, session high/low, equal highs/lows) | B→A; R2, R6 |
| Fixed multiple of R | Not ICT. R6 tested a fixed 2R, which raised the win rate from 19% to about 35% but did not clear costs. |
| End-of-day exit if neither is hit | R2 (EOD hour), R1 |

## 13. Risk-to-reward requirements

- Minimum planned R:R of 3 in R2 and R5. This is their choice; the B sources do not agree on one number.
- Realised R:R must be reported separately from planned R:R.
- R2's realised average setup R:R was 3.64, with a 15% win rate. The break-even win rate was 21.6%.

## Trade management (optional; each is a separate trial)

- Move the stop to break-even at x R. R1 moves at 3R.
- Partial close at 1R. R5's trade-management mode roughly halved total P&L in its own test.
