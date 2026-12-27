# 24. ETF Dip (buy-only, cash account) [Experimental]

2026-12-27. Buy short dips in US ETFs that are in a long uptrend. Real daily prices (Twelve Data, dividend-adjusted),
simulated trades, no live record. Code `arbbot/ict/etf_dip.py`, config `configs/ict/etf_dip2.json`, variant
`rsi25_open_nostop_ma5`, full output `results/ict/etf11-dip/report.md`. Not an ICT entry; related to card 23.

## Rules

Markets: SPY, QQQ, DIA, IWM, XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV, XLY. Check once a day after the close.

1. Buy signal: close above the 200-day average and RSI(2) under 25. Buy at the next open.
2. Five equal slots, 20% of the account each. More signals than free slots: lowest RSI first. No leverage.
3. Sell signal: close above the 5-day average, or the tenth close after the buy signal. Sell at the next open.
4. No stop loss. In the 1999-2012 selection every variant with a stop did worse than the same one without.

## Results after costs (0.06% a round trip)

| Period | Trades | Win % | Average trade | t | Weeks with a buy | Account a year | Worst drop | SPY held: a year / worst drop |
|---|---|---|---|---|---|---|---|---|
| 1999-2012, chosen on | 1,742 | 64.4 | +0.21% | 2.52 | 71% | +4.9% | -15.8% | +2.8% / -55.2% |
| 2013 to 2026-12-24, read once (**passed**) | 2,153 | 65.2 | +0.18% | 3.07 | 82% | +5.3% | -13.1% | +14.2% / -33.7% |
| 2025 to 2026-12-24 | 345 | 62.0 | +0.15% | 1.10 | 91% | +5.0% | -10.4% | +14.0% / -18.8% |

2026: -0.9%, with November -4.5% and December -2.8%. Other losing years since 2013: 2015, 2018 (-10.3%), 2023.

**Holding SPY made far more since 2013.** The rule is invested about 45% of the time and falls less. Interest on idle cash is
not counted.

## Checks

- Two engines (the trade list and the account loop) gave the same trades. The round 10 version also matched `prop_swing`.
- Both the open and the limit entries make about zero on random paths, and removing later bars does not change the past.
- **Exits like these win about 63% of trades on random prices.** The win rate is not the edge; the average trade is.
- Random buy days in the same uptrends with the same exits: +0.07% a trade (best of 200 tries +0.11%), the rule +0.23%.
- Sector ETFs, never used before this family of rounds: 2,750 trades, +0.21%, t 4.13.
- Second data source: HistData one-minute US100 and US500, 2013-2026, filled at 09:31: 73.5% and 70.9% wins, +0.47% and
  +0.22%. Filled at 10:00: 70.8% and 67.7%, +0.47% and +0.20%.
- Costs doubled: +3.4% a year. Five times as high: it loses. Every buy a day late: +0.15% a trade.

## Limits

- Twelve months ahead, by resampling the test months: 1 in 10 below -5%, middle +6%, 1 in 10 above +16%, a losing year 1 in 4.
  Live results are usually worse than a backtest, so plan below the middle.
- No stop: the worst single trade lost 17.8% (about 3.6% of the account). The ETFs fall together, so five slots can lose at once.
- Picked from 16 variants here and after 348 trials in this research family. SPY, QQQ, DIA and IWM were partly seen before.
- About 160 trades a year: in a taxable account gains are short-term. Taxes are not counted.
- 2013-2026 has now been read. Only new days can add clean evidence.
