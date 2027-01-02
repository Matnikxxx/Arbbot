# ICT strategy research library

This folder holds documentation-only research into ten Inner Circle Trader (ICT) strategies. It contains no backtests and no trading code. It does not touch Arbbot's Pairs or Statistical Arbitrage work, and it makes no claim that any strategy is profitable.

## Start here

| File | Purpose |
|---|---|
| `ICT_RESEARCH_FINAL_REPORT.md` | Findings, limitations and the next-phase shortlist |
| `ICT_STRATEGY_COMPARISON.md` | Comparison table, overlaps and the shared parametric core |
| `RESEARCH_METHODOLOGY.md` | How the research was done; source labels A-E; metrics; validation pitfalls |
| `SOURCES.md` | Every source, with its label and access status |
| `COMMON_DEFINITIONS.md` | Swing, pool, sweep, displacement, FVG, MSS, OB, breaker, OTE, killzones: qualitative rule plus proposed measurable rule |
| `REPOSITORY_REVIEW.md` | Analysis of the six GitHub implementations, with file and line references |
| `MARKETS.md` | Instruments, venue types, sessions and data requirements |

## Strategy folders

Each strategy folder contains five files:

| File | Content |
|---|---|
| `strategy.md` | Overview, theory, HTF/LTF analysis, sessions, bias, examples, weaknesses, failure conditions, coding difficulties, objective and subjective rules |
| `entry_rules.md` | Entry, invalidation and no-trade conditions |
| `exit_rules.md` | Stop, target and R:R |
| `mathematical_definitions.md` | Proposed measurable rules (D) with configurable parameters |
| `sources.md` | Claim-by-claim sources, implementations, disagreements and open items |

The ten folders:

- `01_ICT_2022_MODEL`
- `02_SILVER_BULLET`
- `03_JUDAS_SWING`
- `04_UNICORN_MODEL`
- `05_TURTLE_SOUP`
- `06_OTE`
- `07_POWER_OF_THREE`
- `08_LONDON_KILL_ZONE`
- `09_NEW_YORK_AM`
- `10_AMD`

### Where the 25 required topics are

| Topic numbers | Topic | File |
|---|---|---|
| 1, 3-9, 16-18, 21-25 | Overview, history, theory, analysis, sessions, bias, examples, weaknesses, rules | `strategy.md` |
| 10, 14, 15 | Entry, invalidation, no-trade conditions | `entry_rules.md` |
| 11-13 | Stop, target, R:R | `exit_rules.md` |
| 2, 19, 20 | Original explanation, GitHub and TradingView implementations | `sources.md` (summary in `strategy.md` §2) |
| 24 in measurable form | Objective rules as maths | `mathematical_definitions.md` |

## Key caveats

- **No original ICT material was inspected.** YouTube and other primary sites were blocked by this session's network policy. "ICT's rule" always means "a community or code source reports it as ICT's rule".
- **Every numeric threshold is either a repository's own choice or this library's proposal.** None is presented as official ICT.
- **All example charts are schematic and hypothetical.** No real prices are used.
- **The coded real-data tests found** (R1, R2, R5, R6) were negative or inconclusive after costs.

## Saved strategies

**Not a strategy**: `30_MIX_AND_LEARNING_SEARCH/` (momentum plus dips, a yearly re-trained model, month-end).

**US100 ten-day low, and the stack of three**: `35_US100_TEN_DAY_LOW/` (73% wins with a loss of 1.6 wins; stacked with the gold flush and USDJPY four down: 141 trades since 2022, 77% wins, a gain every year).

**US100 and US500 oversold limit order**: `37_INDEX_OVERSOLD_LIMIT/` (73% wins in both periods, a loss of 1.1 to 1.5 wins, every year since 2011 up, about 29 trades a year since 2022; number 1 of 5, accepted by the user).

**AUDCAD and NZDCAD snap-back**: `38_AUDCAD_NZDCAD_SNAPBACK/` (86% wins since 2022, a loss of 2.6 wins, about 15 trades a year, all five years up; returns too low for the user, replaced by card 39).

**AUDCAD, NZDCAD and EURGBP snap-back**: `39_LINKED_CROSSES_SNAPBACK/` (83% wins since 2022, a loss of 3.1 wins, about 45 trades a year, 6 to 15% a year at 2% risk; number 2 of 5, accepted by the user).

**US100 strong day with the trend**: `40_US100_STRONG_DAY/` (76% wins since 2022, a loss of 2.2 wins, about 27 trades a year, 3 to 11% a year at 2% risk; weakest evidence of the three; number 3 of 5, accepted by the user).

**Buy the dollar after a dip in a quiet market**: `41_DOLLAR_DIP_CALM/` (USDJPY buys, AUDUSD sells; 89% wins before 2022, 59 of 61 since, about 12 trades a year, 2 to 5% a year at 2% risk; dropped 2026-12-28 after it failed a clean test on 2001-2010 prices, see card 43).

**Buy a close at the low, 1:2**: `44_INDEX_LOW_CLOSE_1TO2/` (US100, US500; 46% wins since 2011, 37% before 2010 on daily bars; weak pass of a clean test; number 4, in the simulated forward test).

**Index dip, 85% wins since 2011**: `46_INDEX_BAND_HALF_RANGE/` (US100, US500; loss about 2 wins; 73.5% wins and a small gain before 2010-11, below its pass mark; 95% overlap with card 37; not accepted).

**Saved swing strategies 1 to 4**: `SWING_STRATEGIES.md`.

**Not a strategy**: `53_ONE_DAY_SEARCH/` (90% wins within 24 hours; nothing found).

**Not a strategy**: `52_FOUR_HOUR_SEARCH/` (85% wins within 4 hours; nothing found).

**Not a strategy**: `51_ONE_TO_ONE_SEARCH/` (90% wins at 1:1, over a million versions: none reached 85% before 2022).

**Weak close, 70% wins**: `50_INDEX_LOW_CLOSE_70/` (US100, US500; 72% then 76% wins since 2011, 69% and a small gain before; 44% overlap with card 37; number 4, in the simulated forward test).

**Not a strategy**: `49_INTRADAY_1TO2/` (1:2 and 1:3 targets on 4-hour, 1-hour and 15-minute bars; no version reached 55% wins).

**Not a strategy**: `48_CAD_CROSSES_DEEP/` (AUDCAD and NZDCAD; 88% wins since 2011, 80% and no gain before; 95% overlap with card 39).

**Not a strategy**: `47_TWO_DECADES_SEARCH/` (search for a fourth strategy apart from index dips, including rules that must hold in two decades; nothing accepted).

**Not a strategy**: `45_NZDCAD_DEEP_SNAPBACK/` (68% then 74% wins since 2011, 52% and a loss before; no rule found with 65% wins and half-size losses).

**Not a strategy**: `43_NEW_CROSSES/` (two rules locked on old data failed on unread prices; clean 2000-2010 test of cards 39 and 41).

**Not a strategy**: `42_PERFECT_RECORD_SEARCH/` (rules that never lost before 2022 won 86.6% afterwards, the same as shuffled signals).

**Not a strategy**: `36_FRESH_START_SEARCH/` (gap fills, stretched forex crosses and pair ratios, 11,235 versions: nothing accepted).

**Not a strategy**: `34_FAIR_LOSS_SEARCH/` (high win rate with stops of at most 1.5 targets: real and scrambled data look the same; the gold flush of card 31 is the best match on file).

**High win-rate, rare setups**: `33_OVERSOLD_HIGH_WIN/` (US500 oversold: 92% wins, 91 trades since 2022; USDJPY four down: 26 trades, no loss; both picked after seeing 2022-2026).

**US100 three rules**: `32_US100_THREE_RULES/` (two dip rules plus intraday momentum, sized by volatility; about 25% a year at double size with a -24% worst drop; 46% wins).

**Weekly flush, and the four-part account**: `31_WEEKLY_FLUSH/` (gold and US100 flush buys plus the two dip rules; 61% wins, 1.9 trades a week since 2023; assembled after seeing the results). The same card records the failed every-candle pattern search.

**Two dips on US100**: `29_TWO_DIPS/` (cards 25 and 27 together, half the account each; 59% wins since 2023, 2026 about flat). The same card records the failed time-of-day and trend searches.

**Not a strategy, failed its test**: `28_INVERSION_GAP_VIDEOS/` (inversion gaps from seven videos and our own mixes; 34,176 parameter sets).

**Index Bounce**: `27_INDEX_BOUNCE/`, configs `configs/ict/bounce22.json`, `bounce22_account.json` (US100 and US30, daily, buy-only; about 2.6 trades a week, 60% wins since 2019; passed its test, but 2026 depends on the fill; no live record).

**US100 Dip**: `26_US100_DIP/`, config `configs/ict/dips15.json` (US100, daily, buy-only; passed its test, but fragile to the decision time; about 28 trades a year; no live record).

**Three Down Days**: `25_THREE_DOWN_DAYS/`, configs `configs/ict/multi14.json`, `down3_check.json` (US100 and US500, daily, buy-only; passed its unseen data; about 17 trades a year; no live record).

**ETF Dip**: `24_ETF_DIP/`, config `configs/ict/etf_dip2.json` (buy-only US ETFs, daily; passed its unseen 2013-2026 test; trails holding SPY; no live record).

Candidate for prop challenges: `23_US_INDEX_DIP/` (US indices, daily; not an ICT entry; no forward record).

Cards 13, 18 and 21 (ICT Index and Gold, ICT Forex Frequent, ICT Index Scalp) were deleted on 2026-12-26 at the
user's request, with their configs and forward ledgers. Their results came from a look-ahead bug; the corrected numbers
are kept in `22_PROP_CHALLENGE_SEARCH/strategy.md` and the files remain in the git history.
