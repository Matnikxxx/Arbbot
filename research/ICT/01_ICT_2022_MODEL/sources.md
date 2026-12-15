# ICT 2022 Model: sources

See `../SOURCES.md` for full references and labels.

| Claim | Source(s) | Label |
|---|---|---|
| The series exists: 41 episodes, 2022-01-19 to 2022-06-24 | W1 | B (reports A) |
| Sequence: killzone → sweep → MSS with displacement → FVG entry → stop beyond sweep → opposing-pool target | R2 `models/ict/model_2022/model-2022.md`; R5 `README.md`, `docs/BACKTEST-RESULTS-LOG.md` (strategy descriptions); R6 `README.md` ("How it trades") | C→A |
| R2's model spec cites innercircletrader.net, tradingfinder.com and crypoptionhub.com, not ICT videos | R2 `model-2022.md` | C |
| Stop clustering beyond levels (general FX evidence) | E1, E2 | E (not ICT-specific) |

## 19. GitHub implementations

| Repo | Status | Key finding |
|---|---|---|
| R2 brodenbeck1/ict_trading | Implemented and backtested on NQ 2022-2025 | PF 0.73 / 0.77, net of nothing (no costs), with optimistic fills (`analysis/model-2022-daily-bias-2026-06-13.md`) |
| R5 jwaang/auto-ict | `--strategy ict_2022` | 13 trades, 0% wins, Jan-Apr 2026 ES (`docs/BACKTEST-RESULTS-LOG.md` experiment 3) |
| R6 Tttiiimmm-code/Trading-bot | "Simplified 2022 model", crypto 15m | Gross +0.03R / +0.01R (n.s.); net −0.18R / −0.24R (t ≈ −3) |

Details: `../REPOSITORY_REVIEW.md`.

## 20. TradingView implementations

No 2022-Model Pine script was identified by name in the searches run. TradingView was not reachable. **This is an open item.**

## Disagreements between sources

| Topic | Disagreement |
|---|---|
| Killzones | Window boundaries differ (`strategy.md` §8) |
| Entry point in the FVG | Edge (R2), CE (R3-style), or OB/FVG overlapping OTE (R6) |
| Bias method | Differs in every implementation |
| Minimum R:R | 3 in R2 and R5; R6 tested 1.5-3.0 |

## Open items (needed before any A-level claim)

- Episode numbers and timestamps where ICT defines: the sweep requirement, MSS confirmation (close or wick), FVG entry point, killzone boundaries, and target selection. None was obtained (YouTube blocked).
