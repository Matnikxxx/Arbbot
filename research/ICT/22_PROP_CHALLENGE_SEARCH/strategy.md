# 22. Engine correction and prop-challenge search [Experimental]

2026-12-26. Outcome: no ICT entry passed. Rounds 1 and 2 found nothing; rounds 3 to 5 led to card 23, a US index dip rule; rounds 6 to 9 found nothing faster. Prices are real, trades simulated, index spreads assumed (US100 1.5, US500
0.5 points), one spread of slippage on stops.

## 1. The bug

`silver_bullet._setup_long` accepts an FVG that completes before the MSS bar, but returned the FVG bar as the order bar.
The limit could then fill between the FVG and the MSS, although only the later MSS makes it a trade. Failed setups were
never taken; successful ones were entered early. The order now goes live at the later of the two bars, and is dropped if
the FVG was run through or the target reached before that.

Check on a driftless random walk at zero cost (card 21 windows, two years): old engine 747 trades, +0.93R a trade,
t 10.3; fixed engine 341 trades, -0.08R, t -0.8.

## 2. Saved strategies on the fixed engine

| Strategy | Period | Trades | Win % | Net R a trade | Before the fix |
|---|---|---|---|---|---|
| 13 Index and Gold: US100 / US500 / gold / DIA | 2021-12 to 2026-11 | 402 / 356 / 427 / 155 | 35 / 34 / 37 / 28 | -0.36 / -0.50 / -0.60 / -0.17 | +0.63 / +0.43 / +0.32 / +0.94 |
| 18 Forex: EURUSD / GBPUSD / USDJPY / AUDUSD | 2021-12 to 2026-11 | 116 / 94 / 120 / 117 | 38 / 46 / 52 / 47 | -0.18 / -0.24 / -0.11 / -0.04 | +0.57 pooled |
| 19 Index Scalp: US100 / US500 | 2021-12 to 2026-11 | 140 / 124 | 48 / 38 | -0.13 / -0.45 | +0.50 pooled |
| 21 Index Scalp Balanced: US100 / US500 | 2021-12 to 2026-11 | 484 / 441 | 37 / 36 | -0.26 / -0.34 | +0.55 pooled |

In the prop replay, cards 13 and 18 pass 0 to 2% of challenges. In the three re-run grids (index scalp 1 and 3, forex
round 7) no candidate qualifies. Index grid 2 (card 20) and forex rounds 1 to 6 were not reviewed on the fixed engine.

## 3. Search

Sources: four video transcripts supplied by the user. The "mech model" and "Forever model" lessons and the 12-hour
course's trading-plan lesson were read closely; the rest of the two long courses (about 200,000 words) was only mapped and
keyword-searched. Code: `arbbot/ict/prop_models.py`. Selection on 2018-2022; holdout 2023-01 to 2026-12-24.

**Round 1** (`configs/ict/prop_search.json`, 20 candidates): inversion FVG after a sweep, with and without trend and SMT;
15-minute rejection box with a 200 EMA; opening-range baseline. None qualified. The inversion model at 1:1 won 52.1%
of 1,627 trades: +0.05R before costs, -0.03R after. SMT and trend filters made it worse. The holdout was not read.

**Round 2** (`configs/ict/prop_search2.json`, 12 intraday momentum candidates, not ICT). Chosen: `noise_b1.0_tp1`. At each
half hour, go with price once it is outside the normal move for that time of day; hard stop at half the 14-day average
range; target 1R; leave when price is back inside the band.

| Period | Trades | Win % | Net R a trade | t |
|---|---|---|---|---|
| Development 2018-2022 | 1,888 | 41.5 | +0.047 | 2.83 |
| Holdout 2023 to 2026-12-24 | 1,352 | 42.5 | +0.031 | 1.56 |
| 2026 only | 365 | 37.0 | -0.002 | -0.04 |

It **fails** the rule set in advance (holdout t >= 1.65). By year, 2025 lost 13.5R and 2026 is flat.

Challenge replay on the holdout only, against the same trades with their average edge removed (generic assumed rules, 166
overlapping starts, share of all starts; the rest failed or had not finished):

| Rules | Risk | Pass | Pass with no edge |
|---|---|---|---|
| 2-step 10%/5%, daily 5%, max 10% | 0.5% / 1% | 28% / 38% | 8% / 32% |
| 2-step 8%/5%, best day <= 40% | 0.5% / 1% | 30% / 40% | 13% / 33% |
| 1-step 10%, daily 3%, trailing 6%, best day <= 30% | 0.5% / 1% | 33% / 31% | 27% / 23% |

**Round 3** (`prop_search3.json`, 16 daily swing candidates, five index markets, chosen on 2011-2018): all 12 candidates
with an ICT-style entry lost after costs. All four RSI(2) baselines were positive. The chosen one missed its holdout bar
(t 1.57). The round 2 momentum rule was re-tested unchanged on unseen data: 11,550 trades, -0.03R, t -4.5. **Rejected.**

**Round 4** (`prop_search4.json`, `prop_search4_etf.json`): the round 3 rule, frozen, passed on US index ETFs 1993-2010
(t 2.60) and failed on four non-US markets (t 0.53). Kept for US indices only.

**Round 5** (`prop_search5.json`): challenge replay on four US indices. See `23_US_INDEX_DIP/strategy.md`.

**Round 6** (`prop_search6.json`, aim: pass within six months and trade most weeks): seven textbook components (wider dips,
turn of the month, Donchian breakouts) on US indices, gold, silver, oil and five currency pairs, tested on data to 2012.
**None qualified** (best: turn of the month, t 1.56 against 1.65), so the portfolio is the card 23 rule alone. On 2013-2026,
at the risk chosen on dev (2.5% / 2.5% / 2%), it passed within six months in 8.8% (2-step 10%/5%), 1.8% (2-step 8%/5%) and
6.3% (1-step) of starts, and failed in 36%, 37% and 73%. A new trade came in 41% of weeks.

**What a six-month pass needs** (idealised simulation: normal daily returns, always invested, best risk level, consistency
rule and costs ignored):

| Annual Sharpe | 2-step 8%/5% pass / fail | 2-step 10%/5% | 1-step 10%, trailing 6% |
|---|---|---|---|
| 0 (no edge) | 33% / 62% | 29% / 70% | 24% / 73% |
| 0.5 | 44% / 51% | 39% / 53% | 33% / 64% |
| 1.0 | 54% / 41% | 50% / 42% | 43% / 54% |
| 2.0 | 75% / 16% | 71% / 25% | 65% / 26% |

The card 23 rule has a Sharpe of about 0.46 and is out of the market most of the time.

**Rounds 7 to 9** (aim: a pass in about a month, forex and index symbols, trades most weeks; `arbbot/ict/prop_fast.py`). All
choices on 2011-2018. **Nothing qualified, so 2019-2026 was not read in any of the three.** Forex costs: FXCM median spreads
by New York half hour (measured 2021-11 to 2026-11, applied to all years) plus an assumed half-pip commission.

| Idea | Variants | Best net R a trade | t |
|---|---|---|---|
| Night reversion, nine forex pairs (round 7) | 6 | -0.025 | -2.9 |
| London breakout of the Asian range, forex | 2 | -0.053 | -4.0 |
| Index overnight hold, US100 and US500 | 3 | -0.016 | -0.9 |
| Daily RSI(2) reversion, forex | 2 | -0.019 | -1.6 |
| Night reversion, large stretches only: forex / US indices (round 8) | 12 / 12 | +0.006 / -0.001 | 0.7 / -0.1 |
| Card 23 dip rule on 65 to 195 minute bars (round 9) | 6 | +0.068 | 1.56 |

Night reversion on forex is large before costs (+0.05 to +0.10R over 20,000 trades) and is used up by costs. Part of it may
not be real: HistData quotes look like bid prices, and a widening spread moves the bid down and back.

The same idealised simulation with a limit of one month (21 trading days), at the risk level with the most passes:

| Annual Sharpe | 2-step 8%/5% pass / fail | 2-step 10%/5% | 1-step 10%, trailing 6% |
|---|---|---|---|
| 0 (no edge) | 20% / 77% | 17% / 83% | 24% / 76% |
| 1.0 | 26% / 71% | 22% / 74% | 28% / 72% |
| 2.0 | 34% / 55% | 29% / 67% | 33% / 67% |

So a one-month pass is mostly luck even with an edge four times that of card 23.

## 4. Limits

- Cumulative trials: 332. The holdouts of rounds 2 to 6 have been read and cannot be used as clean evidence again.
- Transcript models are partly discretionary (draw on liquidity, "clean" gaps). The coded version is one reading of them.
- A pass rate must always be compared with the no-edge rate: a high-win-rate, small-target setup passes some challenges
  by luck alone.
