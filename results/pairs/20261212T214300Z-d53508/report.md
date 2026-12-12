# Pairs Trading research run 20261212T214300Z-d53508

> Historical backtest (hypothetical): simulated trading on past data with modelled costs. Not live or paper results; past simulated performance does not predict future returns.

## Executive summary

**Classification: Rejected.** development run, test period not evaluated: train net Sharpe -0.65, validation -0.64; validation is not positive after costs

Selected from 12 configurations (0 invalid combinations skipped). Deflated Sharpe ratio on test (vs 12 trials): n/a. Development run: the test period was not evaluated.

## Research configuration

Selected overrides: `{'entry_z': 2.5, 'exit_z': 0.0, 'formation_days': 252, 'hedge': 'ols', 'zscore_window': 60}`.

Full parameters are in `summary.json` and `config.json`.

## Data coverage

Data available 2014-11-28 to 2026-12-10. 27 of 42 universe symbols used. Provider: Twelve Data, adjustment `['all']`. Adjustment probe: {'all_includes_dividends': True, 'overlap_rows': 502, 'ratio_first': 0.7621545893719807, 'ratio_last': 0.8130692961823773, 'ratio_steps': 8, 'step_dates': ['2018-03-14', '2018-06-14', '2018-09-13', '2018-11-29', '2019-03-14', '2019-06-13', '2019-09-13', '2019-11-29'], 'symbol': 'KO'}.

**Survivorship:** Universe = current listings/constituents applied to the past (no point-in-time membership or delisted securities available). Results are survivorship-biased and likely optimistic.

Per-symbol coverage: `coverage.csv`.

## Methodology

Follows `docs/strategies/PAIRS_TRADING.md`: same-industry economic prior, return-correlation pre-filter (not proof), Engle-Granger in both directions (Bonferroni x2) with Benjamini-Hochberg FDR across all tested pairs, positive hedge ratio, half-life band, beta-stability and cost-tradability filters, Johansen recorded as a cross-check. Walk-forward formation/trading windows; log-price spread z-score rules; signals at the close, fills at the next open; rolling-ADF breakdown exits; time stop in half-lives.

## Candidate discovery funnel (sums over formation windows)

- **train** (10 formation windows): stocks_in_window 270, stocks_eligible 165, candidate_pairs 46, passed_correlation 46, tested_coint 46, passed_coint 12, passed_fdr 9, passed_filters 5, selected 5
- **validation** (4 formation windows): stocks_in_window 108, stocks_eligible 84, candidate_pairs 28, passed_correlation 28, tested_coint 28, passed_coint 10, passed_fdr 6, passed_filters 4, selected 4

## Backtest results (selected configuration)

| Phase | Total | CAGR | Vol | Sharpe | Sortino | Calmar | Max DD | Trades | Win | PF | Turnover/day |
|---|---|---|---|---|---|---|---|---|---|---|---|
| train net | -0.26% | -0.05% | 0.08% | -0.65 | -0.12 | -0.17 | -0.30% | 3 | 0.00% | 0.00 | 0.05% |
| validation net | -0.15% | -0.07% | 0.12% | -0.64 | -0.29 | -0.26 | -0.28% | 3 | 0.00% | 0.00 | 0.12% |
| train gross | -0.23% | -0.05% | 0.08% | -0.60 | -0.11 | -0.16 | -0.28% | 3 | 0.00% | 0.00 | 0.05% |
| validation gross | -0.12% | -0.06% | 0.12% | -0.52 | -0.24 | -0.23 | -0.27% | 3 | 0.00% | 0.00 | 0.12% |

![equity](equity.png)

Break-even all-in cost (bps per $ traded): train -40.4, validation -21.4

## Cost sensitivity (test period)

![costs](costs.png)

## Risk analysis

- train: avg gross 0.25%, avg |beta| exposure 0.01%, avg max sector net 0.00%, ES95 -0.00%, by regime {'calm': {'days': 420, 'annual_return': -0.0004045908072255911, 'volatility': 0.0006470501683878775, 'sharpe': -0.6252850659688834}, 'normal': {'days': 419, 'annual_return': -0.00014912426841897305, 'volatility': 0.0010024543956993013, 'sharpe': -0.14875915458971636}, 'stressed': {'days': 420, 'annual_return': -0.0009890316663151212, 'volatility': 0.0006871065045743353, 'sharpe': -1.4394153740806597}}
- validation: avg gross 0.68%, avg |beta| exposure 0.05%, avg max sector net 0.04%, ES95 -0.00%, by regime {'calm': {'days': 10, 'annual_return': 0.0, 'volatility': 0.0, 'sharpe': 0.0}, 'normal': {'days': 208, 'annual_return': 0.0, 'volatility': 0.0, 'sharpe': 0.0}, 'stressed': {'days': 285, 'annual_return': -0.001315308293298452, 'volatility': 0.0015587528012782836, 'sharpe': -0.8438209652100125}}

## Top-ranked pairs

| pair | industry | rank_score | validation_median_eg_p | consistent_val_test |
|---|---|---|---|---|
| LBTYA/LBTYK | Liberty Global | 0.7312 | 0.005779 | False |
| Z/ZG | Zillow | 0.7188 | 0.006283 | False |
| HEI/HEI.A | HEICO | 0.4375 | 0.007872 | False |
| UA/UAA | Under Armour | 0.3625 | n/a | False |


![pair](top_pair.png)

## Experimental variants (not selected; reported separately)

- hedge=kalman: validation Sharpe -0.01

## Out-of-sample evaluation

The test period was not used for selection. The selected configuration and each experimental variant were evaluated on it once in this run; earlier evaluations are counted in `results/pairs/test_access/`.

## Limitations

- Universe = current listings/constituents applied to the past (no point-in-time membership or delisted securities available). Results are survivorship-biased and likely optimistic.
- Every stock assumed borrowable at the scenario's general-collateral fee unless listed in hard_to_borrow / not_shortable. Actual availability unknown (assumption).
- Dividends are inside adjusted prices; no separate dividend cash flows (short legs pay them through price).
- Fractional adjusted shares; no rebate interest on short proceeds; flat cost model per scenario plus square-root impact.
- Formation p-values have low power on one year of data; selection is not proof of cointegration.
- Results are one historical path; Sharpe standard errors are reported in summary.json.

## Final classification

**Rejected**: development run, test period not evaluated: train net Sharpe -0.65, validation -0.64; validation is not positive after costs

