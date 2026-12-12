# Strategy comparison 20261212T184123Z-a9042e

> Historical backtest (hypothetical): simulated trading on past data with modelled costs. Not live or paper results; past simulated performance does not predict future returns.

## Classifications (independent)

- **pairs**: Insufficient data: test period has 752 days and 0 trades (need >= 250 days and >= 20 trades)
- **statarb**: Rejected: no edge out of sample even before costs (gross Sharpe -0.13, net -0.76)

## Metrics

| Criterion | pairs | statarb |
|---|---|---|
| Train net Sharpe | -0.43 | -0.01 |
| Validation net Sharpe | 0.82 | -0.50 |
| Test net Sharpe | 0.00 | -0.76 |
| Test gross Sharpe | 0.00 | -0.13 |
| Test CAGR | 0.00% | -1.93% |
| Test max drawdown | 0.00% | -8.83% |
| Test Sortino | 0.00 | -1.06 |
| Test volatility | 0.00% | 2.52% |
| Test daily turnover | 0.00% | 17.57% |
| Test avg gross exposure | 0.00% | 86.75% |
| Test trading costs ($) | 0.00 | 40100.71 |
| Test borrow costs ($) | 0.00 | 6323.66 |
| Test trades / episodes | 0.00 | 6008.00 |

## Robustness

- pairs: {'validation_sharpe_min': 0.6585553242737349, 'validation_sharpe_median': 0.9965135720160663, 'validation_sharpe_max': 1.1362923483244685, 'share_positive': 1.0}, DSR test n/a, break-even n/a bps
- statarb: {'validation_sharpe_min': -2.1374592158653707, 'validation_sharpe_median': -0.7237685462521056, 'validation_sharpe_max': -0.37034019694124626, 'share_positive': 0.0}, DSR test 0.00, break-even -1.2 bps

## Note

Each strategy is classified on its own evidence; this comparison does not pick a winner.

