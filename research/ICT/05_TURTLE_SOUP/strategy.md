# Turtle Soup (ICT adaptation)

Sections 10-15 are in `entry_rules.md` and `exit_rules.md`. Sections 2, 19 and 20 are in `sources.md`.

## 1. Overview

A failed-breakout reversal. Price trades beyond a marked high or low, takes the liquidity there, fails to hold, and reverses back inside. The trade fades the breakout.

The **original** setup, by Connors and Raschke, is defined on daily 20-day extremes (E8 via W5-W7). The **ICT adaptation** applies it to any liquidity pool and adds a lower-timeframe MSS before entry (R2; B→A).

## 2. Original explanation

There are two origins, and they must not be conflated:

1. **Connors and Raschke, *Street Smarts* (1995 or 1996; sources disagree).** As summarised by W5-W7, the long setup is:
   - today makes a new 20-day low;
   - the previous 20-day low is at least about 4 sessions old;
   - a buy stop is placed at the previous 20-day low.

   "Turtle Soup Plus One" triggers one session later and needs a previous low at least 3 sessions old (W7). **The book was not read.** These details come from secondary summaries.
2. **ICT's adaptation.** Attributed to ICT by R2 and its cited sites (innercircletrader.net, fxopen.com, fluxcharts.com). **No ICT video was inspected.**

## 3. History

- The name plays on the "Turtles", Richard Dennis's trend-following traders, whose 20-day breakout entries are what the setup fades (W5, W8).
- The 1995/1996 publication date is disputed between sources.
- ICT later used the name for liquidity-raid reversals generally.

## 4. Market theory

- **Connors/Raschke logic (B).** A meaningful share of 20-day breakouts fail and snap back.
- **ICT logic (B→A).** The breakout takes buy- or sell-side liquidity, and the reversal is the real move.
- **Evidence.** E1 and E2 document stop clustering and stop-driven acceleration in FX. That is consistent with breakouts through clustered stops, but does not establish that fading them is profitable.

## 5. Concepts

- Liquidity pools (§2), including 20-day extremes
- Sweep with rejection (§3)
- MSS (§7)
- FVG or OB (§6, §8)

## 6. Higher-timeframe analysis

Pools are marked on a higher timeframe. R2: "mark pools on HTF (15m-daily)".

Classic version: daily bars only.

## 7. Lower-timeframe analysis

ICT version: after the sweep, require an LTF MSS opposite the sweep, then enter on the retrace (R2: "don't catch the wick blindly").

## 8. Sessions and times

- Classic: none (daily bars).
- ICT version: none required by R2's spec. Killzones are an optional filter (D).

## 9. Bias

- Classic: none.
- ICT: optional. The reversal direction is set by the swept side.

## 16. Bullish example (schematic, hypothetical)

**Classic.**

1. Day D prints a new 20-day low.
2. The prior 20-day low was set 6 sessions earlier.
3. A buy stop sits at that prior low and fills when price trades back up through it.
4. The stop is below day D's low.

**ICT.**

1. A 15m equal-lows pool is swept.
2. A 1m close occurs back above the pool.
3. A 1m MSS leaves an FVG.
4. Buy the retrace. The stop is below the sweep wick. The target is the range high.

## 17. Bearish example (schematic, hypothetical)

The mirror image at a 20-day high, or at an equal-highs pool.

## 18. Invalid example (schematic)

1. Price breaks the 20-day high and closes above it for the next 3 bars without returning inside.
2. That is a successful breakout. No soup.
3. R2 suggests classifying such re-breaks ("runs") separately as research data.

## 21. Weaknesses

- Fading breakouts loses badly in trends.
- The ICT version shares every free parameter of the 2022 sequence.

## 22. Failure conditions

- Trend continuation.
- Volatility expansion after news.

## 23. Coding difficulties

- Classic: simple and fully objective. 20-day windows; the age of the previous extreme.
- ICT: pool selection, rejection window and MSS definition.

## 24. Objective rules

The classic rules are fully objective. The ICT version is objective once the parameters are fixed.

## 25. Subjective rules

- ICT version: which pools are "marked".
- Trade management.
