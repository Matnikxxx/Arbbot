# NY AM Kill Zone: sources

| Claim | Source(s) | Label |
|---|---|---|
| 08:30-11:00 NY for indices; 07:00-10:00 for forex | R2 `concepts/ict/time_and_price/killzones/killzones.md` | C→A |
| 07:00-11:00 ET | R5 | C |
| 12:00-15:00 UTC fixed | R6 `ict_bot/ict/killzones.py:8` | C |
| 12:00-15:00 GMT | R2 Mmari notes | C, from notes |
| ONS 05:00-09:15; OR 09:30-10:00 as pools | R2 `models/ict/model_2022/model-2022.md` | C |
| NY AM: 11 trades, 9.1% wins, −131.5 points on NQ 2022-2025 | R2 analysis file | C (their result; no costs; optimistic fills) |

## 19. GitHub implementations

R2, R5 and R6 (as killzone filters in their 2022-model implementations). See `../REPOSITORY_REVIEW.md`.

## 20. TradingView implementations

Killzone indicators (W25). Not read.

## Open items

- The ICT original NY AM definition, and whether it differs by asset class.
