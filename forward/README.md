# Forward test of cards 37, 39, 40, 50 and 371 (simulation, no orders)

Started 2026-12-28 at the user's request, after card 41 was dropped. It asks one question: do strategies 1 to 4 still work on prices that were not
used to choose them?

- **Strategies**: 1 = card 37 (US100 and US500 dips), 2 = card 39 (AUDCAD, NZDCAD, EURGBP), 3 = card 40 (US100 strong day),
  4 = card 50 (US100 and US500 close at the low), added later on 2026-12-28 at the user's request,
  371 = card 37's signal with a fixed take profit of one average range and no day limit, added on 2027-01-01 when the user chose it. Rules are frozen in
  `arbbot/ict/forward_set.py`. Each card is judged on its own trades; the ledger's balance is only the user's combined account
  of 1 to 3. Cards 50 and 371 each have their own $1,000 balance, so the first three stay as booked.
- **First signal day**: 2026-11-16, the first session after the last price used in the research. Days before 2026-12-28 had already happened when
  the test was set up, but no round had read them for these rules.
- **Money**: $1,000 at the start, 2% of the closed balance at risk per trade, no real money.
- **Prices**: Yahoo Finance five-minute bars (free, unofficial). The backtest used HistData CFDs. Costs are assumed: 0.02% a trade, 6% (index) or 2%
  (forex) a year financing.
- **Engine check**: on HistData minutes it gives the same entry, exit and result for all 1,521 trades in the first three cards' own lists, for all 478 of card 50 and for all 355 of 371.
- **Feed check**: for signals from 2026-10-19 to 2026-11-13, seven of eight trades appear on both Yahoo and HistData with results within 0.03R. One AUDCAD
  trade (signal 2026-11-12) exists only on HistData, so single trades can differ between feeds.
- **Fixed before the first booking** (2026-12-28): on five-minute bars the forex exit was taken at 20:00 instead of 16:40.

## To check it

1. `gh api -X POST repos/matnikxxx/arbbot/actions/workflows/ict-forward-set.yml/dispatches -f ref=claude/youthful-cray-ybro3d`
2. Save the lines between `=== TRADES CSV ===` and `=== END ===` of the job log to a scratch file.
3. `python -m arbbot.ict.forward_set book <file>`, then commit `forward/set/ledger.csv`.

Check at least every six weeks: Yahoo keeps five-minute bars for 60 days, and older days are lost.

## Rules of the test

- No change to rules, markets, risk or start date. Finished trades stay as first booked.
- Forward results are never mixed into backtest results.
- About 90 trades a year are expected from cards 37, 39 and 40, and about 30 each from cards 50 and 371. Card 371 trades
  card 37's signals again, so the two are alternatives and their results are never added together. 20 to 25 trades can show that something is badly broken, not that it works.

# Old tests (void)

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
