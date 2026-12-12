# Statistical Arbitrage research run 20261212T183307Z-d55f59

> Historical backtest (hypothetical): simulated trading on past data with modelled costs. Not live or paper results; past simulated performance does not predict future returns.

## Executive summary

**Classification: Rejected.** no edge out of sample even before costs (gross Sharpe -0.13, net -0.76)

Selected from 12 configurations. Deflated Sharpe on test: 0.00. Test-set evaluations recorded so far: 1.

## Research configuration

Universe size 137. Selected overrides: `{'adjust_rate': 0.3, 'dead_band': 0.75, 'n_factors': 8, 'residual_window': 60}`. Parameters: `{'model': 'pca', 'estimation_window': 252, 'factor_rule': 'fixed', 'n_factors': 8, 'residual_window': 60, 'max_ar_coef': 0.97, 'dead_band': 0.75, 'clip_s': 3.0, 'sizing': 'signal', 'neutralize': ['dollar', 'factors', 'sector'], 'gross_target': 1.0, 'max_weight': 0.05, 'vol_target': None, 'max_gross': 2.0, 'rebalance_days': 1, 'adjust_rate': 0.3, 'min_trade_weight': 0.0005, 'max_participation': 0.05}`.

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
| train net | -0.24% | -0.05% | 2.25% | -0.01 | -0.02 | -0.01 | -5.88% | 9929 | 56.46% | 1.00 | 17.42% |
| validation net | -2.32% | -1.17% | 2.33% | -0.50 | -0.76 | -0.22 | -5.39% | 4233 | 56.44% | 0.97 | 18.08% |
| test net | -5.66% | -1.93% | 2.52% | -0.76 | -1.06 | -0.22 | -8.83% | 6008 | 57.49% | 0.94 | 17.57% |
| forward net | -1.05% | -1.12% | 3.06% | -0.35 | -0.57 | -0.36 | -3.13% | 2007 | 58.89% | 0.97 | 17.66% |
| train gross | 8.05% | 1.56% | 2.25% | 0.70 | 1.15 | 0.51 | -3.06% | 9929 | 58.66% | 1.05 | 17.41% |
| validation gross | 0.92% | 0.46% | 2.32% | 0.21 | 0.32 | 0.12 | -3.95% | 4229 | 58.03% | 1.01 | 18.08% |
| test gross | -1.07% | -0.36% | 2.52% | -0.13 | -0.18 | -0.06 | -5.95% | 6010 | 59.25% | 0.99 | 17.57% |
| forward gross | 0.44% | 0.47% | 3.06% | 0.17 | 0.27 | 0.17 | -2.70% | 2007 | 60.49% | 1.01 | 17.66% |

![equity](equity.png)

Break-even cost (bps per $ traded): train 3.1, validation 0.6, test -1.2, forward 0.7

## Cost sensitivity (test period)

- optimistic: Sharpe -0.45, total -3.38%
- base: Sharpe -0.76, total -5.66%
- conservative: Sharpe -1.66, total -11.79%
- zero: Sharpe -0.13, total -1.07%

![costs](costs.png)

## Risk analysis

- train: avg gross 87.23%, avg |beta| 0.27%, max factor exposure 0.0004, avg positions 135.9, by regime {'calm': {'days': 420, 'annual_return': -0.002953117040068132, 'volatility': 0.01723478288862912, 'sharpe': -0.17134634414318564}, 'normal': {'days': 419, 'annual_return': -0.014908896860533009, 'volatility': 0.019062206969813596, 'sharpe': -0.7821180875930234}, 'stressed': {'days': 420, 'annual_return': 0.017136061132684934, 'volatility': 0.02923595681168935, 'sharpe': 0.586129649973811}}
- validation: avg gross 85.77%, avg |beta| 0.25%, max factor exposure 0.0002, avg positions 136.3, by regime {'normal': {'days': 262, 'annual_return': 0.007815152896959813, 'volatility': 0.021042833192414137, 'sharpe': 0.3713926174055852}, 'stressed': {'days': 241, 'annual_return': -0.03252945691305045, 'volatility': 0.025412351026352146, 'sharpe': -1.2800648345884251}}
- test: avg gross 86.75%, avg |beta| 0.28%, max factor exposure 0.0002, avg positions 136.6, by regime {'calm': {'days': 201, 'annual_return': -0.01026063505249211, 'volatility': 0.025223227412305392, 'sharpe': -0.40679310719318823}, 'normal': {'days': 457, 'annual_return': -0.04128137338936715, 'volatility': 0.02473971875383285, 'sharpe': -1.668627432677324}, 'stressed': {'days': 94, 'annual_return': 0.06897931003954759, 'volatility': 0.02658841042570228, 'sharpe': 2.594337492732067}}
- forward: avg gross 85.42%, avg |beta| 0.38%, max factor exposure 0.0001, avg positions 135.6, by regime {'calm': {'days': 99, 'annual_return': 0.04528817511649368, 'volatility': 0.030964336134424567, 'sharpe': 1.4625915091441153}, 'normal': {'days': 138, 'annual_return': -0.05104075546608839, 'volatility': 0.030271867753479252, 'sharpe': -1.6860788333822614}}

## Experimental and alternative models (not selected; reported separately)

- sizing=inverse_vol: validation Sharpe -0.30, test Sharpe -0.58
- factor_rule=mp: validation Sharpe -0.70, test Sharpe -0.50
- model=sector: validation Sharpe -1.19, test Sharpe -0.45

## Out-of-sample evaluation

Test data were not used for selection; evaluations are counted in `results/statarb/test_access/`.

## Limitations

- Universe = current listings/constituents applied to the past (no point-in-time membership or delisted securities available). Results are survivorship-biased and likely optimistic.
- Every stock assumed borrowable at the scenario's general-collateral fee unless listed in hard_to_borrow / not_shortable. Actual availability unknown (assumption).
- Dividends are inside adjusted prices; no separate dividend cash flows.
- Factor exposures are measured with estimated loadings; realised exposures differ.
- One historical path per configuration; see Sharpe standard errors in summary.json.

## Final classification

**Rejected**: no edge out of sample even before costs (gross Sharpe -0.13, net -0.76)

