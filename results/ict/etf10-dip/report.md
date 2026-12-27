# ROUND TEN: buy-only ETF dip rule

Pre-registered 2026-12-27 before any result. Goal changed by the user: no prop rules; win rate over 60%, a trade nearly every week, profit in the past and now. Card 23's dip rule, buy-only, in a cash account: 5 equal slots, no leverage, 0.06% cost a round trip (double on stops), signals at the close, fills at the next open. Markets: SPY, QQQ, DIA, IWM and the nine original sector SPDRs, which no earlier round used. Two variants: RSI(2) under 10 and under 25; the one with the most active weeks is kept if on 1999-2012 its t is at least 2 (weekly sums) and it wins 60%. Then 2013 to 2026-12-24 is read once; it passes with t >= 1.65, 60% wins and a profit in 2025-2026. SPY, QQQ, DIA and IWM were seen in earlier rounds in all years. Cumulative trials 334. [Experimental]

| Variant | Trades checked in both engines | Dev summary | Weeks with a buy % |
|---|---|---|---|
| rsi10 | 2863 | {'trades': 912, 'win_pct': 67.2, 'avg_trade_pct': 0.178, 'avg_win_pct': 1.32, 'avg_loss_pct': -2.16, 'worst_pct': -14.9, 't': 1.57} | 47.0 |
| rsi25 | 5982 | {'trades': 1747, 'win_pct': 63.9, 'avg_trade_pct': 0.139, 'avg_win_pct': 1.4, 'avg_loss_pct': -2.09, 'worst_pct': -14.9, 't': 1.7} | 71.0 |

Chosen on dev: None

END OF ROUND
