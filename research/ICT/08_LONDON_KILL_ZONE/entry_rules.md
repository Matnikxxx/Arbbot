# London Kill Zone: entry rules

## 10. Entry

The 2022-model entry (`../01_ICT_2022_MODEL/entry_rules.md`), with these restrictions:

| # | Restriction | Measurable (D) |
|---|---|---|
| 1 | Window | Bar open time ∈ [02:00, 05:00) NY by default. Alternatives: [03:00, 05:00) (R5); [01:00, 05:00) (W23). |
| 2 | Pools | Asia H/L (window per configuration), midnight open, PDH/PDL |
| 3 | Sequence | Sweep of a London pool → MSS → FVG retrace |

## 14. Invalidation

As in the 2022 model. In addition, cancel unfilled orders at the window end (configurable: or keep until 09:30).

## 15. No-trade conditions

- Outside the window.
- The Asia range is wider than X × ATR(daily) (D, optional). This is an untested filter idea, not a sourced rule.
- High-impact European or UK data inside the window (D).
