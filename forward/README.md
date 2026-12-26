> **VOID (2026-12-26).** All three ledgers were booked with an entry engine that had a look-ahead bug, so the
> balances ($1,157.93 index/gold, $997.24 forex, $976.84 scalp) are not real results. The ledgers were deleted on 2026-12-26 at the
> user's request (still in the git history).
> Re-running the same days on the fixed engine gives: index/gold 2 trades, -2.46R; forex 1 trade, -0.50R; scalp 3
> trades, -3.94R; no winners (2026-12-16 was re-run on futures data, not the ETFs first used). Do not book new days.

# ICT day-trading forward test (simulation, no orders)

Started 2026-12-17 at the user's request. Each day the user asks to check the previous trading day; the
frozen day-trading strategy (`research/ICT/12_DAY_TRADING_SLOTS/strategy.md`, rules frozen in
`configs/ict/daytrade.json`) is run on that day's 1-minute bars and the trades are booked here.

- Markets and costs: `configs/ict/forward.json`. From 2026-12-17: US100 = NQ=F, US500 = ES=F, US30 = YM=F
  (Yahoo Finance 1-minute front-month futures, about 23 hours a day, so every 01:00-16:00 NY slot runs) and
  GOLD = XAU/USD (Twelve Data). 2026-12-16 was booked on the QQQ/SPY/DIA ETFs (11:00-16:00 slots only).
  Spreads assumed. Yahoo keeps 1-minute bars for about 30 days, so check each day within that time.
- Money: start balance $1,000; each trade risks 1% of the current balance; net R includes the assumed spread
  and one spread of slippage on stops.
- Never change the rules, markets or risk during the test. Never place orders. Forward results are reported
  separately from backtests and never mixed into them.

## Daily procedure

1. Run the `ict-forward` workflow with `date` = the New York trading date to check:
   `gh api -X POST repos/matnikxxx/arbbot/actions/workflows/ict-forward.yml/dispatches -f ref=claude/youthful-cray-ybro3d -f inputs[date]=YYYY-MM-DD`
2. Copy the CSV between `=== TRADES CSV ===` and `=== END ===` from the job log to a scratch file.
3. `python -m arbbot.ict.forward ledger <file> --date YYYY-MM-DD` appends the trades to `ledger.csv`,
   compounds the balance and adds the day to `days.csv` (also with 0 trades). It refuses a date already booked.
4. Commit `forward/` and report each entry, its result and the new balance.

## Second forward test: ICT Forex Frequent strategy (from 2026-12-21)

Separate test, separate money: `forward/forex/ledger.csv` and `forward/forex/days.csv`, start $1,000, 1% risk per
trade, compounding. Never combined with the index/gold test above.

- Strategy: `research/ICT/18_ICT_FOREX_FREQUENT/strategy.md`; frozen config `configs/ict/forward_forex.json`
  (Twelve Data 5-minute EUR/USD, GBP/USD, USD/JPY, AUD/USD; assumed spreads). If Twelve Data is out of daily
  credits, `configs/ict/forex_frequent_yahoo.json` gives the same rules on Yahoo 1-minute FX (say which was used).
- Daily: run `ict-forward` with `inputs[config]=configs/ict/forward_forex.json`, save the CSV, then
  `python -m arbbot.ict.forward ledger <file> --date YYYY-MM-DD --config configs/ict/forward_forex.json`.
- The `reason` column shows the full-target path; `net_r` is the managed result (half off halfway, stop to breakeven).

## Third forward test: ICT Index Scalp strategy (from 2026-12-21)

Separate test, separate money: `forward/scalp/ledger.csv` and `forward/scalp/days.csv`, start $1,000, 1% risk per
trade, compounding. Never combined with the other two tests.

- Strategy: `research/ICT/21_ICT_INDEX_SCALP_BALANCED/strategy.md`; frozen config `configs/ict/ict_index_scalp.json`
  (Yahoo 1-minute NQ=F and ES=F; assumed spreads 1.5 and 0.5 points; stop at least 3 spreads; half off halfway,
  stop to breakeven). Yahoo keeps about 30 days of 1-minute bars, so book each day within that time.
- Daily: run `ict-forward` with `inputs[config]=configs/ict/ict_index_scalp.json`, save the CSV, then
  `python -m arbbot.ict.forward ledger <file> --date YYYY-MM-DD --config configs/ict/ict_index_scalp.json`.
