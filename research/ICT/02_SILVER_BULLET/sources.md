# Silver Bullet: sources

| Claim | Source(s) | Label |
|---|---|---|
| Three windows 03-04, 10-11, 14-15 NY | W2; W4 script title "LDN 03:00-04:00, AM 10:00-11:00, PM 14:00-15:00" as summarised; R2 `models/ict/silver_bullet/silver-bullet.md`; R5 `docs/BACKTEST-RESULTS-LOG.md` | B→A, C→A |
| "First 5-minute FVG after 10:00", after a run on liquidity | W3 (describes testing a video's stated rules) | B |
| Sweep of 09:00 hourly range, then displacement, then FVG/OB/BB entry | R1 `strategy.md` (from "YouTube back-testing walkthrough with FX Replay") | C (via B) |
| 3-pip sweep and 5-pip FVG as "real ICT rules" | R3 `strategies/silver_bullet.py:12-18` | C. No supporting A or B source found. |
| R2 spec relaxes the sweep/MSS requirement; cites innercircletrader.net, fxopen, howtotrade, ultimamarkets | R2 `silver-bullet.md` | C |

## 19. GitHub implementations

| Repo | Result |
|---|---|
| R1 | 78 trades, 2020-2025 NQ, −0.087R mean before costs (recomputed from its `trades.csv`); the video's +44.4% is not reproducible |
| R3 | Committed report shows 0 trades |
| R5 | 7 trades, 0% wins, Jan-Apr 2026; 4 trades, 50% wins, −$893, Mar-Apr 2026 |
| R2 | Specification only |

## 20. TradingView implementations (titles only; code not read)

- "Silver Bullet ICT Strategy [TradingFinder] 10-11 AM NY Time + FVG" (open source)
- "ICT NY Silver Bullet Sessions" (protected source)

(W4)

## Disagreements

- Whether a sweep is required.
- Whether the FVG must form inside the window.
- Stop placement (three different rules).
- Target (draw, range side, or fixed 2R).

## Open items

- ICT's own SB video(s): title, date, timestamps for the window times and the entry rule.
