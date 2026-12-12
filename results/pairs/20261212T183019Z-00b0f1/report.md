# Pairs Trading research run 20261212T183019Z-00b0f1

> Historical backtest (hypothetical): simulated trading on past data with modelled costs. Not live or paper results; past simulated performance does not predict future returns.

## Executive summary

**Classification: Insufficient data.** test period has 752 days and 0 trades (need >= 250 days and >= 20 trades)

Selected from 12 configurations (0 invalid combinations skipped). Deflated Sharpe ratio on test (vs 12 trials): n/a. Test-set evaluations recorded so far: 1 (1 distinct configurations).

## Research configuration

Selected overrides: `{'entry_z': 2.5, 'exit_z': 0.0, 'formation_days': 252, 'hedge': 'ols', 'zscore_window': 60}`.

Full parameters are in `summary.json` and `config.json`.

## Data coverage

Data available 2014-11-28 to 2026-12-10. 137 of 139 universe symbols used. Provider: Twelve Data, adjustment `['all']`. Adjustment probe: {'all_includes_dividends': True, 'overlap_rows': 502, 'ratio_first': 0.7621545893719807, 'ratio_last': 0.8130692961823773, 'ratio_steps': 8, 'step_dates': ['2018-03-14', '2018-06-14', '2018-09-13', '2018-11-29', '2019-03-14', '2019-06-13', '2019-09-13', '2019-11-29'], 'symbol': 'KO'}.

**Survivorship:** Universe = current listings/constituents applied to the past (no point-in-time membership or delisted securities available). Results are survivorship-biased and likely optimistic.

Per-symbol coverage: `coverage.csv`.

## Methodology

Follows `docs/strategies/PAIRS_TRADING.md`: same-industry economic prior, return-correlation pre-filter (not proof), Engle-Granger in both directions (Bonferroni x2) with Benjamini-Hochberg FDR across all tested pairs, positive hedge ratio, half-life band, beta-stability and cost-tradability filters, Johansen recorded as a cross-check. Walk-forward formation/trading windows; log-price spread z-score rules; signals at the close, fills at the next open; rolling-ADF breakdown exits; time stop in half-lives.

## Candidate discovery funnel (sums over formation windows)

- **train** (10 formation windows): stocks_in_window 1370, stocks_eligible 1360, candidate_pairs 2030, passed_correlation 1366, tested_coint 1366, passed_coint 92, passed_fdr 11, passed_filters 10, selected 10
- **validation** (4 formation windows): stocks_in_window 548, stocks_eligible 548, candidate_pairs 836, passed_correlation 679, tested_coint 679, passed_coint 45, passed_fdr 6, passed_filters 5, selected 5
- **test** (6 formation windows): stocks_in_window 822, stocks_eligible 822, candidate_pairs 1254, passed_correlation 856, tested_coint 856, passed_coint 37, passed_fdr 0, passed_filters 0, selected 0
- **forward** (2 formation windows): stocks_in_window 274, stocks_eligible 274, candidate_pairs 418, passed_correlation 244, tested_coint 244, passed_coint 13, passed_fdr 1, passed_filters 1, selected 1

## Backtest results (selected configuration)

| Phase | Total | CAGR | Vol | Sharpe | Sortino | Calmar | Max DD | Trades | Win | PF | Turnover/day |
|---|---|---|---|---|---|---|---|---|---|---|---|
| train net | -0.64% | -0.13% | 0.30% | -0.43 | -0.20 | -0.11 | -1.20% | 13 | 30.77% | 0.49 | 0.20% |
| validation net | 1.11% | 0.55% | 0.67% | 0.82 | 0.45 | 1.30 | -0.43% | 6 | 83.33% | 6.76 | 0.24% |
| test net | 0.00% | 0.00% | 0.00% | 0.00 | 0.00 | 0.00 | 0.00% | 0 | n/a | n/a | 0.00% |
| forward net | -0.01% | -0.01% | 0.14% | -0.05 | -0.01 | -0.07 | -0.09% | 1 | 0.00% | 0.00 | 0.08% |
| train gross | -0.54% | -0.11% | 0.30% | -0.37 | -0.17 | -0.10 | -1.13% | 13 | 30.77% | 0.54 | 0.20% |
| validation gross | 1.15% | 0.58% | 0.68% | 0.85 | 0.47 | 1.37 | -0.42% | 6 | 83.33% | 7.23 | 0.24% |
| test gross | 0.00% | 0.00% | 0.00% | 0.00 | 0.00 | 0.00 | 0.00% | 0 | n/a | n/a | 0.00% |
| forward gross | 0.00% | 0.00% | 0.14% | 0.01 | 0.00 | 0.01 | -0.09% | 1 | 100.00% | inf | 0.08% |

![equity](equity.png)

Break-even all-in cost (bps per $ traded): train -21.5, validation 95.9, test n/a, forward -0.1

## Cost sensitivity (test period)

- optimistic: Sharpe 0.00, total 0.00%
- base: Sharpe 0.00, total 0.00%
- conservative: Sharpe 0.00, total 0.00%
- zero: Sharpe 0.00, total 0.00%

![costs](costs.png)

## Risk analysis

- train: avg gross 0.99%, avg |beta| exposure 0.23%, avg max sector net 0.18%, ES95 -0.00%, by regime {'calm': {'days': 420, 'annual_return': -0.0011018174837379878, 'volatility': 0.0021676194926237846, 'sharpe': -0.5083076100244412}, 'normal': {'days': 419, 'annual_return': -0.0014288751084049686, 'volatility': 0.002463407085100682, 'sharpe': -0.5800401878549315}, 'stressed': {'days': 420, 'annual_return': -0.0013082360709448348, 'volatility': 0.003951576208787444, 'sharpe': -0.3310668963021903}}
- validation: avg gross 1.32%, avg |beta| exposure 0.41%, avg max sector net 0.35%, ES95 -0.01%, by regime {'normal': {'days': 262, 'annual_return': 0.0038953283318266534, 'volatility': 0.007971953034551867, 'sharpe': 0.48862911195582887}, 'stressed': {'days': 241, 'annual_return': 0.007341541762327292, 'volatility': 0.005096388859880175, 'sharpe': 1.440537989579528}}
- test: avg gross 0.00%, avg |beta| exposure 0.00%, avg max sector net 0.00%, ES95 0.00%, by regime {'calm': {'days': 201, 'annual_return': 0.0, 'volatility': 0.0, 'sharpe': 0.0}, 'normal': {'days': 457, 'annual_return': 0.0, 'volatility': 0.0, 'sharpe': 0.0}, 'stressed': {'days': 94, 'annual_return': 0.0, 'volatility': 0.0, 'sharpe': 0.0}}
- forward: avg gross 0.49%, avg |beta| exposure 0.11%, avg max sector net 0.08%, ES95 -0.00%, by regime {'calm': {'days': 99, 'annual_return': -0.00016079882994441357, 'volatility': 0.0022285820848334512, 'sharpe': -0.07215297611818977}, 'normal': {'days': 138, 'annual_return': 0.0, 'volatility': 0.0, 'sharpe': 0.0}}

## Top-ranked pairs

| pair | industry | rank_score | validation_median_eg_p | consistent_val_test |
|---|---|---|---|---|
| EOG/VLO | Oil, Gas & Consumable Fuels | 0.6089 | 2.903e-06 | False |
| CI/UNH | Health Care Providers & Services | 0.5911 | n/a | False |
| C/PNC | Banks | 0.5875 | n/a | False |
| DHR/TMO | Life Sciences Tools & Services | 0.5661 | 0.0002227 | False |
| HAL/SLB | Energy Equipment & Services | 0.5446 | n/a | False |
| C/USB | Banks | 0.5232 | n/a | False |
| ADI/NVDA | Semiconductors & Semiconductor Equipment | 0.5018 | 0.0003371 | False |
| AVGO/TXN | Semiconductors & Semiconductor Equipment | 0.4804 | 0.0003405 | False |
| CRM/MSFT | Software | 0.4589 | n/a | False |
| AEP/SO | Electric Utilities | 0.4375 | n/a | False |


![pair](top_pair.png)

## Experimental variants (not selected; reported separately)

- hedge=kalman: validation Sharpe 0.22, test Sharpe 0.00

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

**Insufficient data**: test period has 752 days and 0 trades (need >= 250 days and >= 20 trades)

