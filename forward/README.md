# ICT day-trading forward test (simulation, no orders)

Started 2026-12-17 at the user's request. Each day the user asks to check the previous trading day; the
frozen day-trading strategy (`research/ICT/12_DAY_TRADING_SLOTS/strategy.md`, rules frozen in
`configs/ict/daytrade.json`) is run on that day's 1-minute bars and the trades are booked here.

- Markets and costs: `configs/ict/forward.json`. US100 = QQQ, US500 = SPY, US30 = DIA (US-session ETFs: only
  the 11:00-16:00 NY slots can trade), GOLD = XAU/USD (all 01:00-16:00 slots). Twelve Data 1-minute bars in
  New York time; spreads assumed.
- Money: start balance $1,000; each trade risks 1% of the current balance; net R includes the assumed spread
  and one spread of slippage on stops.
- Never change the rules, markets or risk during the test. Never place orders. Forward results are reported
  separately from backtests and never mixed into them.

## Daily procedure

1. Run the `ict-forward` workflow with `date` = the New York trading date to check:
   `gh api -X POST repos/matnikxxx/arbbot/actions/workflows/ict-forward.yml/dispatches -f ref=claude/youthful-cray-ybro3d -f inputs[date]=YYYY-MM-DD`
2. Copy the CSV between `=== TRADES CSV ===` and `=== END ===` from the job log to a scratch file.
3. `python -m arbbot.ict.forward ledger <file>` appends the trades to `ledger.csv` and compounds the balance
   (it refuses a date already booked). A day with no trades is recorded in `days.csv` with 0 trades.
4. Commit `forward/` and report each entry, its result and the new balance.
