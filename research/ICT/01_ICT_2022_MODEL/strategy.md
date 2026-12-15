# ICT 2022 Mentorship Model

Sections 10-15 (entry, stop, target, R:R, invalidation, no-trade conditions) are in `entry_rules.md` and `exit_rules.md`. Sections 2, 19 and 20 (sources and implementations) are in `sources.md`. Measurable rules are in `mathematical_definitions.md`. Labels A-E follow `../RESEARCH_METHODOLOGY.md`.

## 1. Strategy overview

The "2022 model" is an intraday reversal-continuation entry sequence. The core sequence is reported consistently by every source reviewed:

1. Wait for a killzone.
2. Price sweeps a liquidity pool.
3. Price displaces the other way, causing a market structure shift (MSS) and leaving a fair value gap (FVG).
4. Enter on the retrace into the FVG.
5. Place the stop beyond the swing that made the sweep.
6. Target the opposing liquidity.

Sources: R2 `model-2022.md`; R5; R6 README (B→A, C→A).

## 2. Original ICT explanation and references

Reportedly taught in the free "2022 ICT Mentorship" YouTube series: 41 episodes, 2022-01-19 to 2022-06-24, according to aggregator W1. **The episodes were not watched in this session.** No episode number or timestamp can be given for any specific rule. See `sources.md`, Open items.

## 3. History and development

| Claim | Basis |
|---|---|
| The series ran January-June 2022 on YouTube | W1 (aggregator, B) |
| It packages concepts taught in earlier paid mentorships (liquidity, FVG, killzones, OTE) | Community sources' description (B). Not verified against originals. |
| Coded versions appeared in 2025-2026 GitHub repositories | R2, R5, R6 commit dates |

## 4. Market theory and logic

**ICT's narrative (B→A).** The market is "delivered" by an algorithm (ICT calls it IPDA) between pools of resting orders. A run on stops (the sweep) supplies liquidity for large participants to enter the opposite way. Displacement and the FVG it leaves show that this happened.

**What independent evidence says.**

- Stop-loss orders do cluster just beyond salient levels in FX, and crossing them can accelerate price (E1, E2).
- No peer-reviewed study tests the claim that sweeps followed by an MSS predict the next move.
- The algorithmic-delivery claim is not testable as stated.

## 5. Required indicators and concepts

All defined in `../COMMON_DEFINITIONS.md`:

- swing points (§1)
- liquidity pools (§2)
- sweep (§3)
- displacement (§5)
- FVG (§6)
- MSS (§7)
- killzones (§11)
- draw on liquidity and bias (§12)
- optionally OTE / premium-discount (§10)

## 6. Higher-timeframe analysis

**Qualitative (B→A).** Establish a daily bias and a draw on liquidity from daily and 4h structure. Trade only in the bias direction.

Implementations differ:

- R2 gates on order flow plus draw on liquidity, and optionally a 4h confirmation.
- R5 uses four factors: structure, liquidity draw, premium/discount and raid status.
- R6 has an optional HTF bias, which "did not beat the plain baseline on train".

## 7. Lower-timeframe analysis

The sweep → MSS → FVG sequence is read on 1-5m bars.

- R2 uses 1-5m, with 2m as the default.
- R5 resamples to 1, 5 or 15m.
- R6 uses 15m. That is coarser than most descriptions, which matters.

## 8. Session and time requirements

Killzones in NY time. Boundaries differ by source (`../COMMON_DEFINITIONS.md` §11):

| Source | London | NY AM | NY PM |
|---|---|---|---|
| R2 | 02-05 | 07-10 | 13:30-16 |
| R5 | 03-05 | 07-11 | – |
| R6 | 07-10 UTC (fixed) | 12-15 UTC (fixed) | – |

## 9. Directional bias rules

Trade only in the bias direction:

- longs after a sell-side sweep when bias is bullish;
- shorts after a buy-side sweep when bias is bearish.

How bias is determined is the least specified part of the model. R2's bias study (720 combinations) found at best 54.2% day-direction accuracy, on 35% of days. That figure is not corrected for selection.

## 16. Bullish example (schematic, hypothetical; no real prices)

1. Daily bias is bullish.
2. During 07:00-10:00 NY, price trades below the overnight low, which is a live sell-side pool.
3. Two 2m bars later, price closes back above it.
4. A large up-candle closes above the last swing high (an MSS) and leaves a 3-candle gap.
5. Price retraces into the gap. A limit buy fills.
6. The stop is one tick below the sweep low. The target is the previous-day high.

## 17. Bearish example (schematic, hypothetical)

1. Bias is bearish.
2. In the NY AM killzone, price runs above relative equal highs and closes back below them.
3. A displacement candle closes below the last swing low and leaves a bearish FVG.
4. A sell limit is placed in the FVG.
5. The stop is above the sweep high. The target is the previous-day low.

## 18. Invalid example (schematic)

1. A sweep of the overnight low occurs.
2. Price breaks above the swing high only with wicks; no bar closes above it. So there is no MSS under a close rule.
3. Any FVG that forms is outside the killzone.
4. Alternatively, the setup is valid, but the nearest opposing pool is only 1.5R away, which is below the minimum R:R.

Result: no trade.

## 21. Known weaknesses

- Many degrees of freedom (pools, swing size, displacement size, windows, bias method). The overfitting risk is high.
- Setups are infrequent: about 17 fills per year in R2 on NQ. Statistical power is low.
- Tight stops make costs a large fraction of risk (R6).
- The bias component is discretionary in the sources.

## 22. Failure conditions

- **Trending days**, where the "sweep" is a genuine breakout and the stop is hit.
- **Choppy days**, with repeated sweeps and no follow-through. R5 reports 0% wins in a choppy period (`docs/BACKTEST-RESULTS-LOG.md`, experiment 3).
- **News spikes** inside the killzones (08:30 releases).

## 23. Coding difficulties

- Confirmation lags of swings and FVGs (look-ahead risk).
- Choosing which swing defines the MSS.
- Pool bookkeeping: first breach only; when a pool is consumed.
- Limit-fill realism, and stop-versus-target order within a bar.
- DST-correct sessions.
- Choosing the target pool causally.

## 24. Objective rules (codable now)

- FVG geometry.
- Session windows (once chosen).
- Sweep with close-back (given $\delta$ and $m$).
- MSS as a close beyond a defined swing.
- Stop beyond the sweep extreme.
- Minimum R:R.
- Target = nearest live opposing pool.

## 25. Subjective rules (need an operational choice)

- Daily bias and draw on liquidity.
- Which pools "matter".
- What counts as displacement.
- Which FVG to use when several form.
- Discretionary trade management.
