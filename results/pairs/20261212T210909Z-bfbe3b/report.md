# Pairs Trading research run 20261212T210909Z-bfbe3b

> Historical backtest (hypothetical): simulated trading on past data with modelled costs. Not live or paper results; past simulated performance does not predict future returns.

## Executive summary

**Classification: Insufficient data.** test period has 752 days and 3 trades (need >= 250 days and >= 20 trades)

Selected from 12 configurations (0 invalid combinations skipped). Deflated Sharpe ratio on test (vs 12 trials): 0.24. Test-set evaluations recorded so far: 3 (3 distinct configurations).

## Research configuration

Selected overrides: `{'entry_z': 2.5, 'exit_z': 0.0, 'formation_days': 252, 'hedge': 'ols', 'zscore_window': 40}`.

Full parameters are in `summary.json` and `config.json`.

## Data coverage

Data available 2014-11-28 to 2026-12-10. 493 of 503 universe symbols used. Provider: Twelve Data, adjustment `['all']`. Adjustment probe: {'all_includes_dividends': True, 'overlap_rows': 502, 'ratio_first': 0.7621545893719807, 'ratio_last': 0.8130692961823773, 'ratio_steps': 8, 'step_dates': ['2018-03-14', '2018-06-14', '2018-09-13', '2018-11-29', '2019-03-14', '2019-06-13', '2019-09-13', '2019-11-29'], 'symbol': 'KO'}.

**Survivorship:** Universe = current listings/constituents applied to the past (no point-in-time membership or delisted securities available). Results are survivorship-biased and likely optimistic.

Per-symbol coverage: `coverage.csv`.

## Methodology

Follows `docs/strategies/PAIRS_TRADING.md`: same-industry economic prior, return-correlation pre-filter (not proof), Engle-Granger in both directions (Bonferroni x2) with Benjamini-Hochberg FDR across all tested pairs, positive hedge ratio, half-life band, beta-stability and cost-tradability filters, Johansen recorded as a cross-check. Walk-forward formation/trading windows; log-price spread z-score rules; signals at the close, fills at the next open; rolling-ADF breakdown exits; time stop in half-lives.

## Candidate discovery funnel (sums over formation windows)

- **train** (10 formation windows): stocks_in_window 4930, stocks_eligible 4493, candidate_pairs 11839, passed_correlation 7226, tested_coint 7226, passed_coint 509, passed_fdr 28, passed_filters 26, selected 26
- **validation** (4 formation windows): stocks_in_window 1972, stocks_eligible 1903, candidate_pairs 5343, passed_correlation 3680, tested_coint 3680, passed_coint 267, passed_fdr 27, passed_filters 23, selected 22
- **test** (6 formation windows): stocks_in_window 2958, stocks_eligible 2933, candidate_pairs 8451, passed_correlation 4872, tested_coint 4872, passed_coint 239, passed_fdr 4, passed_filters 2, selected 2
- **forward** (2 formation windows): stocks_in_window 986, stocks_eligible 984, candidate_pairs 2840, passed_correlation 1360, tested_coint 1360, passed_coint 85, passed_fdr 5, passed_filters 5, selected 5

## Backtest results (selected configuration)

| Phase | Total | CAGR | Vol | Sharpe | Sortino | Calmar | Max DD | Trades | Win | PF | Turnover/day |
|---|---|---|---|---|---|---|---|---|---|---|---|
| train net | -0.18% | -0.04% | 0.43% | -0.08 | -0.05 | -0.05 | -0.75% | 31 | 51.61% | 0.91 | 0.50% |
| validation net | 1.09% | 0.54% | 1.03% | 0.53 | 0.44 | 0.44 | -1.25% | 19 | 63.16% | 1.60 | 0.76% |
| test net | 0.11% | 0.04% | 0.23% | 0.16 | 0.04 | 0.15 | -0.25% | 3 | 66.67% | 7.01 | 0.08% |
| forward net | -0.94% | -1.00% | 0.62% | -1.62 | -0.50 | -1.06 | -0.94% | 4 | 0.00% | 0.00 | 0.33% |
| train gross | 0.07% | 0.01% | 0.43% | 0.04 | 0.02 | 0.02 | -0.70% | 31 | 51.61% | 1.04 | 0.50% |
| validation gross | 1.24% | 0.62% | 1.03% | 0.60 | 0.50 | 0.52 | -1.19% | 19 | 63.16% | 1.70 | 0.76% |
| test gross | 0.13% | 0.04% | 0.23% | 0.20 | 0.05 | 0.19 | -0.24% | 3 | 66.67% | 12.42 | 0.08% |
| forward gross | -0.91% | -0.96% | 0.61% | -1.58 | -0.49 | -1.05 | -0.92% | 4 | 0.00% | 0.00 | 0.33% |

![equity](equity.png)

Break-even all-in cost (bps per $ traded): train 0.7, validation 32.0, test 22.6, forward -116.2

## Cost sensitivity (test period)

- optimistic: Sharpe 0.18, total 0.12%
- base: Sharpe 0.16, total 0.11%
- conservative: Sharpe 0.12, total 0.08%
- zero: Sharpe 0.20, total 0.13%

![costs](costs.png)

## Risk analysis

- train: avg gross 2.55%, avg |beta| exposure 0.30%, avg max sector net 0.31%, ES95 -0.07%, by regime {'calm': {'days': 420, 'annual_return': 0.0011479713909352098, 'volatility': 0.00409118790447087, 'sharpe': 0.2805961050287377}, 'normal': {'days': 419, 'annual_return': 0.0005022957022293791, 'volatility': 0.0014520688678169758, 'sharpe': 0.3459172724944685}, 'stressed': {'days': 420, 'annual_return': -0.0027191339144131857, 'volatility': 0.0059865590235052895, 'sharpe': -0.4542064821773127}}
- validation: avg gross 4.04%, avg |beta| exposure 0.72%, avg max sector net 0.76%, ES95 -0.16%, by regime {'normal': {'days': 240, 'annual_return': -0.011220145090346316, 'volatility': 0.00889656119899068, 'sharpe': -1.2611777561446156}, 'stressed': {'days': 263, 'annual_return': 0.020726612612744565, 'volatility': 0.011449877577911004, 'sharpe': 1.81020386215571}}
- test: avg gross 0.25%, avg |beta| exposure 0.02%, avg max sector net 0.02%, ES95 -0.00%, by regime {'calm': {'days': 13, 'annual_return': 0.0, 'volatility': 0.0, 'sharpe': 0.0}, 'normal': {'days': 565, 'annual_return': 0.000579954293584888, 'volatility': 0.002610521762716366, 'sharpe': 0.22216029832343534}, 'stressed': {'days': 174, 'annual_return': -0.0002667391749686512, 'volatility': 0.0007951480542270243, 'sharpe': -0.3354585017854977}}
- forward: avg gross 1.03%, avg |beta| exposure 0.13%, avg max sector net 0.12%, ES95 -0.10%, by regime {'calm': {'days': 44, 'annual_return': -0.05067810613001172, 'volatility': 0.014044656739613819, 'sharpe': -3.608354911734582}, 'normal': {'days': 192, 'annual_return': -0.0007110818343601666, 'volatility': 0.0009244344200609027, 'sharpe': -0.7692074407109591}, 'stressed': {'days': 1, 'annual_return': 0.0, 'volatility': 0.0, 'sharpe': 0.0}}

## Top-ranked pairs

| pair | industry | rank_score | validation_median_eg_p | test_median_eg_p | test_half_life | test_trades | test_win_rate | test_net_pnl | test_sharpe | consistent_val_test |
|---|---|---|---|---|---|---|---|---|---|---|
| CMS/XEL | Multi-Utilities | 0.7418 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | False |
| ADM/BG | Agricultural Products & Services | 0.725 | n/a | 7.085e-11 | 5.474 | 2 | 0.5 | 986.5 | 0.1628 | False |
| KEY/RF | Regional Banks | 0.6587 | n/a | 7.603e-05 | 3.033 | 1 | 1 | 122.4 | 0.06158 | False |
| ADSK/WDAY | Application Software | 0.5913 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | False |
| HPE/HPQ | Technology Hardware, Storage & Peripherals | 0.5852 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | False |
| FISV/XYZ | Transaction & Payment Processing Services | 0.5791 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | False |
| KIM/REG | Retail REITs | 0.573 | 7.643e-06 | n/a | n/a | n/a | n/a | n/a | n/a | False |
| EVRG/EXC | Electric Utilities | 0.5607 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | False |
| INTU/TRMB | Application Software | 0.5546 | 4.536e-05 | n/a | n/a | n/a | n/a | n/a | n/a | False |
| MPWR/MU | Semiconductors | 0.5485 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | False |


![pair](top_pair.png)

## Experimental variants (not selected; reported separately)

- hedge=kalman: validation Sharpe 0.06, test Sharpe -0.05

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

**Insufficient data**: test period has 752 days and 3 trades (need >= 250 days and >= 20 trades)

