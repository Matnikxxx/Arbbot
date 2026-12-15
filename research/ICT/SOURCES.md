# Master source register

Every claim in this library cites one of the identifiers below. The label says what kind of evidence it is (see `RESEARCH_METHODOLOGY.md` Section 2).

**Access record (research session 2026-12-15).** This session's container could not open the following hosts directly. Its network proxy refused them with "this session's network settings don't allow this host":

- www.youtube.com
- www.tradingview.com
- www.mql5.com
- www.forexfactory.com
- innercircletrader.net
- scholar.google.com
- arxiv.org
- www.ssrn.com

A web-search tool was available. For web sources, therefore, **only search-result titles, URLs and the search tool's summaries of those pages were seen.** No full page, video or transcript was read. Every web source below is marked "seen via search summary". Six GitHub repositories were cloned and read in full: source code, documentation and committed outputs.

**No ICT original material (label A) was inspected directly.** Wherever this library says "ICT teaches X", the claim reaches us through a community or coded source that *attributes* X to ICT. It is marked **B→A** or **C→A** ("reported as ICT's rule by ..."). Until someone checks it against the original videos, treat it as unverified.

## A. Original ICT material (identified, not inspected)

| ID | Source | Status |
|---|---|---|
| A1 | The Inner Circle Trader YouTube channel, https://www.youtube.com/@InnerCircleTrader | Host blocked. Not inspected. |
| A2 | "2022 ICT Mentorship" playlist, YouTube playlist id `PLVgHx4Z63paYiFGQ56PjTF1PGePL3r69s` | Known only through the aggregator W1. That aggregator reports 41 videos, from an introduction dated 2022-01-19 to "2022 ICT Mentorship - Episode 41 & Final" dated 2022-06-24, and names Episode 26 "Example Of Tape Reading Practice" and Episode 27 "Counter Trend Ideas". Not verified on YouTube. |
| A3 | ICT Core Content / earlier mentorships (often cited for OTE, killzones, Power of Three) | Only user-uploaded notes appeared in search (W22). Not inspected. No episode or timestamp can be given. |

**Timestamps.** The prompt asks for a video title and timestamp for every ICT claim. None can be given honestly, because no video was watched. Each strategy's `sources.md` lists the gap as an open item.

## B. Community and educational sources (seen via search summary only)

| ID | Source | URL |
|---|---|---|
| W1 | videohighlight.com aggregator of the 2022 ICT Mentorship playlist | https://videohighlight.com/playlist/PLVgHx4Z63paYiFGQ56PjTF1PGePL3r69s |
| W2 | FXOpen, "What Is the ICT Silver Bullet Strategy, and How Does It Work?" | https://fxopen.com/blog/en/what-is-the-ict-silver-bullet-strategy-and-how-does-it-work |
| W3 | Trader's Second Brain, "ICT Silver Bullet: first FVG after 10am" (a test of one video's stated rules) | https://traderssecondbrain.com/strategies/ict-silver-bullet-first-fvg-after-10am |
| W5 | LuxAlgo library, "Turtle Soup" | https://www.luxalgo.com/library/concept/turtle-soup/ |
| W6 | Technical Analysis of Stocks & Commodities, TradersOnline article 2414 (Turtle Soup rules) | https://technical.traders.com/tradersonline/display.asp?art=2414 |
| W7 | TradingMarkets, "Breakout After Failure" (Turtle Soup Plus One) | https://tradingmarkets.com/recent/breakout_after_failure-654653 |
| W8 | TurtleTrader.com, Linda Bradford Raschke profile | https://www.turtletrader.com/trader-raschke/ |
| W12 | LuxAlgo library, "Unicorn" | https://www.luxalgo.com/library/concept/unicorn.md |
| W21 | Audacity Capital, "ICT Optimal Trade Entry (OTE): Explained"; TakeProfitApp OTE guide | https://audacity.capital/trading-guides/optimal-trade-entry/ ; https://takeprofitapp.com/en/learn/ict-optimal-trade-entry-ote |
| W22 | User-uploaded ICT notes on Scribd and Studeersnel (not opened; copyright status unknown) | https://www.scribd.com/document/739283923/Inner-Circle-Trader-Notes |
| W23 | TMGM Academy, "Judas swing"; LuxAlgo library, "Judas Swing" | https://www.tmgm.com/en/academy/trading-academy/judas-swing ; https://www.luxalgo.com/library/concept/judas-swing.md |
| W24 | Power of Three guides: TradingView ideas tag; MQL5 blog 771729; Audacity Capital | https://www.tradingview.com/ideas/powerofthree/ ; https://www.mql5.com/en/blogs/post/771729 ; https://audacity.capital/trading-guides/ict-power-of-three/ |
| W25 | Killzone guides: El Trader Financiado; LuxAlgo "ICT Killzones" indicator page | https://www.eltraderfinanciado.com/en/blog/ict-killzones ; https://www.luxalgo.com/library/indicator/5zSOg8zv-ict-killzones/ |
| W9 | ForexTester blog, "Fair value gap backtest" (vendor study, 264,541 gaps, EURUSD H1) | https://forextester.com/blog/fair-value-gap-backtest/ |
| W10 | FXNX blog, "Do smart money concepts work? Backtest evidence" (vendor study) | https://fxnx.com/en/blog/smart-money-concepts-work-backtest-evidence |
| W11 | MQL5 blog 775689, "Alpha Decay, SMC Traps, and the Problem with Mechanical Fair Value Gaps" | https://www.mql5.com/en/blogs/post/775689 |

## C. Coded implementations

### Pine scripts and indicators (titles seen via search only; code not read)

| ID | Source | URL |
|---|---|---|
| W4 | TradingView "Silver Bullet ICT Strategy [TradingFinder] 10-11 AM NY Time + FVG" (open source); "ICT NY Silver Bullet Sessions" (protected) | https://www.tradingview.com/script/yjZlKGfb ; https://www.tradingview.com/script/g6KHfZPQ |
| W13 | TradingView "ICT Unicorn Model [LuxAlgo]"; "ICT Unicorn Model [Kodexius]" | https://www.tradingview.com/script/1Qz7pb91 ; https://www.tradingview.com/script/LSZLk5vJ |
| W26 | TradingView "Turtle Soup Indicator"; "Turtle Soup Failed Breakout [MarkitTick]" | https://www.tradingview.com/script/28gN99Tw ; https://www.tradingview.com/script/LME1uK6a/ |
| W27 | TradingView "FibAlgo ICT Power of 3"; "HTF Power of Three [Pro]" by toodegrees | https://www.tradingview.com/script/6tMyGoUE ; https://www.tradingview.com/script/dWeooXlh |

### GitHub repositories (cloned and read; full review in `REPOSITORY_REVIEW.md`)

| ID | Repository | HEAD inspected | Commit date |
|---|---|---|---|
| R1 | https://github.com/hindsight-finance/Silver-Bullet-AM-Session | `9f00a85` | 2026-05-11 |
| R2 | https://github.com/brodenbeck1/ict_trading | `f63052e` | 2026-06-30 |
| R3 | https://github.com/Mintjo/ICT-SMC-Forex | `ada4816` | 2026-06-29 |
| R4 | https://github.com/frankabingale1111/smc-backtest | `2349907` | 2026-08-05 |
| R5 | https://github.com/jwaang/auto-ict | `f66d7bd` | 2026-04-14 |
| R6 | https://github.com/Tttiiimmm-code/Trading-bot | `d6af0f0` | 2026-09-18 |

The repositories were cloned with `--depth 1`, so only the head commit was examined. File and line references in this library refer to those commits.

## D. Proposed mathematical interpretations

These are this library's own definitions. They are defined in `COMMON_DEFINITIONS.md` and in each strategy's `mathematical_definitions.md`. They are not ICT rules.

## E. Empirical and academic sources (seen via search summary only)

Peer-reviewed or working-paper empirical studies. **None of them tests an ICT strategy.** They are cited only for the general market facts they establish.

| ID | Source | Relevance |
|---|---|---|
| E1 | Osler, C. L. (2003). "Currency Orders and Exchange Rate Dynamics: An Explanation for the Predictive Success of Technical Analysis." *Journal of Finance* 58(5), 1791-1819. Working-paper version: FRBNY Staff Report 125, https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr125.pdf | Uses about 9,700 stop-loss and take-profit orders at one dealing bank (Sep 1999 - Apr 2000). Take-profit orders cluster at round numbers. Stop-loss orders cluster just beyond them. The closest academic support for resting stop orders beyond obvious levels ("liquidity"). |
| E2 | Osler, C. L., FRBNY Staff Report 150, https://www.newyorkfed.org/research/staff_reports/sr150.html | Reports unusually rapid exchange-rate trends when rates reach levels where stop-loss orders cluster (price cascades). |
| E3 | Andersen, T. G. and Bollerslev, T. (1997). "Intraday Periodicity and Volatility Persistence in Financial Markets." *Journal of Empirical Finance* 4(2-3), 115-158. DOI 10.1016/S0927-5398(97)00004-2 | Strong, regular intraday volatility cycles in FX and equities. This supports session-dependent volatility, which is not the same as session-dependent *direction*. |
| E4 | Bailey, D. H. and López de Prado, M. (2014). "The Deflated Sharpe Ratio." *Journal of Portfolio Management* 40(5), 94-107. https://papers.ssrn.com/abstract=2460551 | Corrects Sharpe ratios for multiple testing and non-normality. |
| E5 | Harvey, C. R., Liu, Y. and Zhu, H. (2016). "...and the Cross-Section of Expected Returns." *Review of Financial Studies* 29(1), 5-68. NBER w20592 | Argues for a t-ratio hurdle above about 3.0 when many factors have been tried. One search record names the third author differently, so check the published version. |
| E6 | Harvey, C. R. and Liu, Y. (2015). "Backtesting." *Journal of Portfolio Management*, Fall 2015. https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF | Haircut for Sharpe ratios under multiple testing. |
| E7 | CME Group, E-mini Nasdaq-100 contract specifications, https://cmegroup.com/markets/equities/nasdaq/e-mini-nasdaq-100.contractSpecs.html | NQ: $20 × index, tick 0.25 = $5. Globex Sunday-Friday with a daily break. MNQ is $2 × index. (Seen via search summary; check the live CME page before use.) |
| E8 | Connors, L. and Raschke, L. B. *Street Smarts: High Probability Short-Term Trading Strategies*. M. Gordon Publishing. Sources give 1995 or 1996. | Origin of "Turtle Soup". The book itself was not read. Its rules are known only through W5-W8. |

**Academic search result.** No peer-reviewed study of ICT or "Smart Money Concepts" strategies was found. The only "backtest evidence" found on the web is from vendors or blogs (W9-W11). It is unreviewed, and its sources disagree with each other.
