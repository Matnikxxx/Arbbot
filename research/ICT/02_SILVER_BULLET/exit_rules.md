# Silver Bullet: exit rules

## 11. Stop-loss

| Variant | Source |
|---|---|
| Sweep extreme ± 1 tick | R1 (`backtest.py:439-442`) |
| Beyond the FVG or the displacement origin | R2 `silver-bullet.md` |
| Swept *swing level* ± 2 pips. Note: this sits inside the sweep wick. | R3 (`strategies/silver_bullet.py:224-228`) |

## 12. Take-profit

| Variant | Source |
|---|---|
| The draw-on-liquidity pool | R2 (B→A) |
| Opposite side of the 09:00 hourly range | R1 |
| Fixed 2R | R3 |

## 13. R:R

- Minimum R:R 2.5 (R1); 2 (R5); fixed 2R (R3). No common ICT number was found.
- R1 moves the stop to break-even at 3R.
- Time exit: R1 closes at end of day. A window-end or session-end exit is a (D) option.
