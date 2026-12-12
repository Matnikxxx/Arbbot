# Statistical Arbitrage research run 20261212T213030Z-80b6e8

> Historical backtest (hypothetical): simulated trading on past data with modelled costs. Not live or paper results; past simulated performance does not predict future returns.

## Executive summary

**Classification: Requires further research.** development run, test period not evaluated: train net Sharpe 0.31, validation 1.34; a single test-period evaluation is needed before any conclusion

Selected from 16 configurations. Deflated Sharpe on test: n/a. Development run: the test period was not evaluated.

## Research configuration

Universe size 137. Selected overrides: `{'adjust_rate': 0.3, 'dead_band': 1.5, 'n_factors': 8, 'rebalance_days': 10, 'residual_window': 60}`. Parameters: `{'model': 'pca', 'estimation_window': 252, 'factor_rule': 'fixed', 'n_factors': 8, 'residual_window': 60, 'max_ar_coef': 0.97, 'dead_band': 1.5, 'clip_s': 3.0, 'sizing': 'signal', 'neutralize': ['dollar', 'factors', 'sector'], 'gross_target': 1.0, 'max_weight': 0.05, 'vol_target': None, 'max_gross': 2.0, 'rebalance_days': 10, 'adjust_rate': 0.3, 'min_trade_weight': 0.0005, 'max_participation': 0.05}`.

## Data coverage

Data available 2014-11-28 to 2026-12-10. 137 of 139 universe symbols used. Adjustment probe: {'all_includes_dividends': True, 'overlap_rows': 502, 'ratio_first': 0.7621545893719807, 'ratio_last': 0.8130692961823773, 'ratio_steps': 8, 'step_dates': ['2018-03-14', '2018-06-14', '2018-09-13', '2018-11-29', '2019-03-14', '2019-06-13', '2019-09-13', '2019-11-29'], 'symbol': 'KO'}.

**Survivorship:** Universe = current listings/constituents applied to the past (no point-in-time membership or delisted securities available). Results are survivorship-biased and likely optimistic.

## Methodology

Follows `docs/strategies/STATISTICAL_ARBITRAGE.md`: rolling factor model (PCA on the correlation matrix of the trailing window, or market + leave-one-out sector regression), residual returns, OU/AR(1) s-scores on cumulative residuals with a mean-reversion filter, dead band and clipping, projection onto dollar/factor/sector neutrality, position caps, gross scaling, partial adjustment; signals at the close, fills at the next open.

## Factor and residual diagnostics (training data)

137 stocks, 252 days (2020-01-03 to 2020-12-31). Mean pairwise correlation 0.565. PC1 explains 58.1%; first 5 explain 73.7%. Noise edge 3.02: 4 eigenvalues above it. Residual excess kurtosis 4.57; share |z|>3 1.46% (normal 0.27%); mean lag-1 autocorrelation -0.0566.

[Experimental] clustering vs sector labels: hierarchical ARI 0.16, k-means on loadings ARI 0.35.

![factors](factors.png)

## Backtest results (selected configuration)

| Phase | Total | CAGR | Vol | Sharpe | Sortino | Calmar | Max DD | Trades | Win | PF | Turnover/day |
|---|---|---|---|---|---|---|---|---|---|---|---|
| train net | 2.25% | 0.45% | 1.50% | 0.31 | 0.47 | 0.17 | -2.60% | 3197 | 50.61% | 1.04 | 3.73% |
| validation net | 4.31% | 2.14% | 1.59% | 1.34 | 2.27 | 1.53 | -1.40% | 1387 | 52.56% | 1.17 | 3.82% |
| train gross | 4.53% | 0.89% | 1.50% | 0.60 | 0.92 | 0.38 | -2.34% | 3199 | 51.98% | 1.08 | 3.73% |
| validation gross | 5.23% | 2.59% | 1.58% | 1.62 | 2.76 | 2.00 | -1.29% | 1387 | 53.71% | 1.21 | 3.82% |

![equity](equity.png)

Break-even cost (bps per $ traded): train 8.1, validation 25.2

## Cost sensitivity (test period)

![costs](costs.png)

## Risk analysis

- train: avg gross 55.68%, avg |beta| 0.40%, max factor exposure 0.0002, avg positions 135.6, by regime {'calm': {'days': 420, 'annual_return': -0.011842857515596106, 'volatility': 0.012744854852574799, 'sharpe': -0.9292265508385553}, 'normal': {'days': 419, 'annual_return': 0.005372514295369767, 'volatility': 0.013160317000292668, 'sharpe': 0.4082359334695577}, 'stressed': {'days': 420, 'annual_return': 0.02019291541838115, 'volatility': 0.018329187074104032, 'sharpe': 1.1016809058002495}}
- validation: avg gross 54.61%, avg |beta| 0.56%, max factor exposure 0.0001, avg positions 135.7, by regime {'normal': {'days': 262, 'annual_return': 0.023452740798001602, 'volatility': 0.015135943980242513, 'sharpe': 1.549473282182816}, 'stressed': {'days': 241, 'annual_return': 0.018879475166815853, 'volatility': 0.01664951785558719, 'sharpe': 1.1339352484901142}}

## Experimental and alternative models (not selected; reported separately)

- sizing=inverse_vol: validation Sharpe 1.25
- factor_rule=mp: validation Sharpe 0.60
- model=sector: validation Sharpe -0.24

## Out-of-sample evaluation

Test data were not used for selection; evaluations are counted in `results/statarb/test_access/`.

## Limitations

- Universe = current listings/constituents applied to the past (no point-in-time membership or delisted securities available). Results are survivorship-biased and likely optimistic.
- Every stock assumed borrowable at the scenario's general-collateral fee unless listed in hard_to_borrow / not_shortable. Actual availability unknown (assumption).
- Dividends are inside adjusted prices; no separate dividend cash flows.
- Factor exposures are measured with estimated loadings; realised exposures differ.
- One historical path per configuration; see Sharpe standard errors in summary.json.

## Final classification

**Requires further research**: development run, test period not evaluated: train net Sharpe 0.31, validation 1.34; a single test-period evaluation is needed before any conclusion

