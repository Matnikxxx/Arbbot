# Turtle Soup: entry rules

There are two separate variants. **Test them as separate strategies.**

## 10a. Classic (Connors/Raschke, as summarised by W5-W7; book not read)

Long:

1. Today's low is a new 20-day low.
2. The previous 20-day low occurred at least 4 sessions earlier.
3. Place a buy stop at the previous 20-day low.

**Summaries disagree on timing.** W6's summary says the close must be at or below the prior low and the buy stop is placed "for the next session". Other summaries read it as an intraday re-entry on the same day. That is a disagreement to resolve from the book.

Plus One variant: the setup completes on the following session, with the previous low at least 3 sessions old (W7).

## 10b. ICT adaptation (R2; B→A)

| # | Condition | Measurable (D) |
|---|---|---|
| 1 | Pool marked on HTF (prior day/week H/L, equal H/L, session extremes, 20-day extremes) | Pool set $\mathcal P$, `../COMMON_DEFINITIONS.md` §2 |
| 2 | Sweep with rejection: close back inside within `rejection_window_bars` | $\text{Sweep}$ with $m$ = rejection window |
| 3 | LTF MSS opposite the sweep within N bars | `MSS` within $M$ |
| 4 | Enter on the retrace (FVG or OB of the MSS leg, or re-entry into range) | Limit at FVG edge or CE |

## 14. Invalidation

- Classic: (D) cancel the buy stop if it is not triggered by the session's end.
- ICT: a close beyond the sweep extreme, or price "re-breaks the swept level" (R2 classifies these as runs).

## 15. No-trade conditions

- The previous extreme is too recent (classic).
- No rejection.
- No MSS.
- R:R below the minimum (D).
