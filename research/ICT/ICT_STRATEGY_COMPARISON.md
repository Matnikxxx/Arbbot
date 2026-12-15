# ICT strategy comparison

**This comparison is not a ranking by profitability.** No strategy here has verified positive net-of-cost evidence (see `REPOSITORY_REVIEW.md` §4).

## Ratings

The ratings below are this library's qualitative judgements (label D), based on the source review:

- **Objective rules.** How much of the rule set can be coded without any operational choice.
- **Subjective rules.** How much requires choices that the sources do not settle.
- **Research readiness.** How soon a pre-registered, cost-inclusive test could be specified.

| Strategy | Complexity | Objective rules | Subjective rules | Markets (as used by sources) | Timeframes | Research readiness |
|---|---|---|---|---|---|---|
| 01 ICT 2022 Model | High (bias + pools + sweep + MSS + FVG + targets) | Medium | High (bias, pool choice, displacement) | NQ, ES, YM (R2, R5); crypto (R6) | Daily/4h bias; 1-5m entry | **Ready to specify.** Three coded references exist, with known pitfalls. |
| 02 Silver Bullet | Medium | High (fixed windows, FVG) | Medium (draw, sweep requirement) | NQ (R1), ES (R5), EURUSD (R3) | 1-5m | **Ready to specify.** Two variants (strict and simple). |
| 03 Judas Swing | Medium | Medium | High (reference level, bias) | FX, gold, indices (B sources) | 5-15m | Needs a reference-level choice, then ready |
| 04 Unicorn | High (breaker ∩ FVG) | Medium (zone definitions) | Medium | Indices, FX (B and C sources) | 1-15m | Needs a breaker-zone definition; samples likely small |
| 05 Turtle Soup (classic) | Low | **Very high** (daily 20-day rules) | Low | Futures, stocks (original) | Daily | **Ready to specify** once the book rules are confirmed |
| 05 Turtle Soup (ICT) | Medium | Medium | Medium | Any | HTF pools, LTF entry | Ready (shares the 2022 machinery) |
| 06 OTE | Low-medium | High once the leg is defined | Medium (which leg) | Any | Any | Ready as a *filter* on other setups; weak standalone definition |
| 07 Power of Three | Medium | Medium | High (open choice, bias; tautology risk) | FX, indices | Daily + 5m | Needs a causal definition; the descriptive day labels are ready |
| 08 London Kill Zone | Filter, not a pattern | High (window) | Inherits from the 2022 model | FX mainly; zero trades on NQ in R2 | 1-15m | Ready as a filter variant of 01 |
| 09 NY AM Kill Zone | Filter, not a pattern | High (window) | Inherits from the 2022 model | Indices, FX | 1-5m | Ready as a filter variant of 01; needs a news calendar |
| 10 AMD | Medium | Medium-high (windows, range, sweep) | Medium (Asia definition) | FX, indices | 5m | **Ready to specify** as a conditional-probability test (M4) |

## Questions answered

**Clearest rules.**

1. Classic Turtle Soup: daily 20-day extremes and fixed age rules, once the book is checked.
2. Silver Bullet: fixed clock windows plus FVG geometry.
3. AMD as a session sequence.

**Easiest to automate.**

1. Classic Turtle Soup.
2. Silver Bullet (simple variant).
3. Killzone filters (08, 09).
4. OTE as a zone calculation.

**Most implementation examples.**

| Strategy | Implementations |
|---|---|
| ICT 2022 Model | R2, R5, R6 |
| Silver Bullet | R1, R3, R5, plus several TradingView scripts by title |
| Killzones | Implemented in every repository except R4 |

**Greatest ambiguity.**

- Power of Three and AMD: the reference open and the Asia range definition, which is inconsistent even within R2.
- Judas Swing: the reference level.
- Daily bias, which every model depends on and no source specifies operationally.

**Need more research before any testing.**

- Unicorn (breaker-zone definition).
- PO3 (a causal signal, not a day label).
- Every strategy's ICT-original definitions (no label-A material inspected).

**Overlaps (results are not independent).**

- 02, 03, 08 and 09 are 01's sequence restricted to time windows.
- 04 and 05 (ICT) are 01's sweep → MSS step, with an extra zone rule.
- 06 is a zone filter usable inside 01, 02 and 04 (R6 uses it inside 01).
- 07 and 10 are the same concept in two framings. Judas (03) is their manipulation step.
- **A positive result in one does not corroborate another.** Overlapping variants must be counted as trials of one family.

## The shared core

Every intraday model reduces to one parametric family:

$$\textbf{time window}\ \times\ \textbf{pool set}\ \times\ \text{Sweep}(\delta,m)\ \times\ \text{MSS}(k,M)\ \times\ \text{zone}\{\text{FVG},\text{OB},\text{breaker},\text{OTE},\cap\}\ \times\ \text{exit}\{\text{pool},\ kR\}$$

The models differ mainly in which window, which pool and which zone. A future test should therefore implement the family once, with each named strategy as a configuration. Each configuration then counts as a trial for multiple-testing purposes.
