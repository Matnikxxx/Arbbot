# Statistical Arbitrage research run 20261212T213504Z-6626b4

> Historical backtest (hypothetical): simulated trading on past data with modelled costs. Not live or paper results; past simulated performance does not predict future returns.

## Executive summary

**Classification: Rejected.** no edge out of sample even before costs (gross Sharpe -0.21, net -0.50)

Selected from 1 configurations. Deflated Sharpe on test: 0.19. Test-set evaluations recorded so far: 5.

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
| test net | -2.22% | -0.75% | 1.48% | -0.50 | -0.77 | -0.18 | -4.25% | 1985 | 49.27% | 0.94 | 3.74% |
| forward net | -0.00% | -0.00% | 1.85% | 0.01 | 0.01 | -0.00 | -1.59% | 698 | 52.15% | 1.00 | 3.84% |
| train gross | 4.53% | 0.89% | 1.50% | 0.60 | 0.92 | 0.38 | -2.34% | 3199 | 51.98% | 1.08 | 3.73% |
| validation gross | 5.23% | 2.59% | 1.58% | 1.62 | 2.76 | 2.00 | -1.29% | 1387 | 53.71% | 1.21 | 3.82% |
| test gross | -0.94% | -0.32% | 1.48% | -0.21 | -0.32 | -0.09 | -3.49% | 1985 | 51.08% | 0.97 | 3.74% |
| forward gross | 0.42% | 0.45% | 1.85% | 0.25 | 0.40 | 0.31 | -1.43% | 698 | 53.72% | 1.03 | 3.84% |

![equity](equity.png)

Break-even cost (bps per $ traded): train 8.1, validation 25.2, test -4.7, forward 3.4

## Cost sensitivity (test period)

- optimistic: Sharpe -0.35, total -1.58%
- base: Sharpe -0.50, total -2.22%
- conservative: Sharpe -0.95, total -4.16%
- zero: Sharpe -0.21, total -0.94%

![costs](costs.png)

## Risk analysis

- train: avg gross 55.68%, avg |beta| 0.40%, max factor exposure 0.0002, avg positions 135.6, by regime {'calm': {'days': 420, 'annual_return': -0.011842857515596106, 'volatility': 0.012744854852574799, 'sharpe': -0.9292265508385553}, 'normal': {'days': 419, 'annual_return': 0.005372514295369767, 'volatility': 0.013160317000292668, 'sharpe': 0.4082359334695577}, 'stressed': {'days': 420, 'annual_return': 0.02019291541838115, 'volatility': 0.018329187074104032, 'sharpe': 1.1016809058002495}}
- validation: avg gross 54.61%, avg |beta| 0.56%, max factor exposure 0.0001, avg positions 135.7, by regime {'normal': {'days': 262, 'annual_return': 0.023452740798001602, 'volatility': 0.015135943980242513, 'sharpe': 1.549473282182816}, 'stressed': {'days': 241, 'annual_return': 0.018879475166815853, 'volatility': 0.01664951785558719, 'sharpe': 1.1339352484901142}}
- test: avg gross 55.43%, avg |beta| 0.37%, max factor exposure 0.0001, avg positions 136.0, by regime {'calm': {'days': 201, 'annual_return': 0.00322419843660991, 'volatility': 0.01622724254887482, 'sharpe': 0.19869046924632755}, 'normal': {'days': 457, 'annual_return': -0.011042171647543873, 'volatility': 0.013898618323905237, 'sharpe': -0.7944798101658526}, 'stressed': {'days': 94, 'annual_return': -0.012563480465486165, 'volatility': 0.015807434002702805, 'sharpe': -0.794783040899492}}
- forward: avg gross 54.06%, avg |beta| 0.37%, max factor exposure 0.0001, avg positions 133.4, by regime {'calm': {'days': 99, 'annual_return': 0.0374081320420184, 'volatility': 0.017835379809772147, 'sharpe': 2.0974115741298758}, 'normal': {'days': 138, 'annual_return': -0.02660048019257286, 'volatility': 0.01883899088365661, 'sharpe': -1.4119907141974137}}

## Experimental and alternative models (not selected; reported separately)

- model=sector: validation Sharpe -0.24, test Sharpe 0.07

## Out-of-sample evaluation

Test data were not used for selection; evaluations are counted in `results/statarb/test_access/`.

## Limitations

- Universe = current listings/constituents applied to the past (no point-in-time membership or delisted securities available). Results are survivorship-biased and likely optimistic.
- Every stock assumed borrowable at the scenario's general-collateral fee unless listed in hard_to_borrow / not_shortable. Actual availability unknown (assumption).
- Dividends are inside adjusted prices; no separate dividend cash flows.
- Factor exposures are measured with estimated loadings; realised exposures differ.
- One historical path per configuration; see Sharpe standard errors in summary.json.

## Final classification

**Rejected**: no edge out of sample even before costs (gross Sharpe -0.21, net -0.50)

