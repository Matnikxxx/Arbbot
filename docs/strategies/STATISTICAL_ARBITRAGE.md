# Multi-Stock Statistical Arbitrage: Factor Models, Residuals and Portfolio Construction

**Status:** permanent educational reference. Read this before changing any Statistical Arbitrage logic in this repository.
**Scope:** research and explanation only. This document contains no trading code, no backtesting engine and no order logic.
**Companion document:** [PAIRS_TRADING.md](PAIRS_TRADING.md) covers two-stock pairs (cointegration tests, hedge-ratio regression, half-life, Kalman hedge ratios, general backtesting biases). This document does **not** repeat that material; it points to it where the same tools are reused and concentrates on what is new when many stocks are traded at once: covariance structure, factor extraction, residual modelling, neutral portfolio construction and portfolio-level risk.

---

## How to read this document

**Hypothetical examples.** Every *illustrative* number, chart and equity curve here (as opposed to quoted published findings) comes from one of two sources, labelled where it appears:

- **Hand-made toy numbers** (a six-stock universe, "A1…B3", and small matrices) chosen so the arithmetic can be followed.
- **A seeded synthetic simulation** of 40 stocks in 4 sectors over 1,250 trading days (see [Appendix A](#appendix-a-how-the-synthetic-examples-were-generated)). All simulation charts carry the watermark *"HYPOTHETICAL / SYNTHETIC DATA - not real market results"*.

**None of it is real backtest performance.** The simulation builds in a small amount of residual mean reversion, tuned so the illustration is informative: weak signal, honest costs. It shows mechanics and the *order of magnitude of cost effects*, not what any real strategy earns.

**Evidence labels.**

| Tag | Meaning |
|---|---|
| **[Established]** | Published in peer-reviewed literature or standard textbooks and widely used. Still not guaranteed to be profitable. |
| **[Common practice]** | Widely used by practitioners; supported mainly by practice and textbooks. |
| **[Experimental]** | Active research or limited evidence. Treat as a hypothesis to test. |

Every method section ends with its **assumptions and weaknesses**.

**Three distinctions to hold throughout**

1. **Systematic versus stock-specific.** A stock's return is split into a part shared with the market, sectors and style factors, and a stock-specific *residual*. Statistical arbitrage tries to trade the residual while *not* taking the shared exposures (Sections 7-14).
2. **Statistically unusual is not profitable.** A residual that is 3 standard deviations from normal may be news, a model error, an untradeable illiquid print, or noise, and even when it is genuine, costs can exceed the expected reversal (Sections 16.4 and 25).
3. **Neutrality, liquidity and execution cost decide the result as much as the signal does** (Sections 4, 14, 25-27).

---

## Contents

1. [Statistical arbitrage fundamentals](#1-statistical-arbitrage-fundamentals)
2. [Time-series versus cross-sectional statistical arbitrage](#2-time-series-versus-cross-sectional-statistical-arbitrage)
3. [Pairs trading versus multi-stock statistical arbitrage](#3-pairs-trading-versus-multi-stock-statistical-arbitrage)
4. [Universe construction and liquidity screening](#4-universe-construction-and-liquidity-screening)
5. [Correlation and covariance matrices](#5-correlation-and-covariance-matrices)
6. [Stationarity and mean reversion](#6-stationarity-and-mean-reversion)
7. [Residual returns and residual modelling](#7-residual-returns-and-residual-modelling)
8. [Principal Component Analysis (PCA)](#8-principal-component-analysis-pca)
9. [Eigenvalues and eigenvectors](#9-eigenvalues-and-eigenvectors)
10. [Explained variance and factor extraction](#10-explained-variance-and-factor-extraction)
11. [Statistical factor models](#11-statistical-factor-models)
12. [Market, sector and style factors](#12-market-sector-and-style-factors)
13. [Regression-based factor decomposition](#13-regression-based-factor-decomposition)
14. [Market and sector neutrality](#14-market-and-sector-neutrality)
15. [Residual Z-score calculations](#15-residual-z-score-calculations)
16. [Multi-stock signal generation](#16-multi-stock-signal-generation)
17. [Clustering and candidate discovery](#17-clustering-and-candidate-discovery)
18. [K-means and hierarchical clustering](#18-k-means-and-hierarchical-clustering)
19. [Portfolio construction and optimisation](#19-portfolio-construction-and-optimisation)
20. [Position sizing and risk allocation](#20-position-sizing-and-risk-allocation)
21. [Volatility targeting and risk parity](#21-volatility-targeting-and-risk-parity)
22. [Kalman filters and dynamic models](#22-kalman-filters-and-dynamic-models)
23. [Machine-learning-assisted statistical arbitrage](#23-machine-learning-assisted-statistical-arbitrage)
24. [Regime detection and changing relationships](#24-regime-detection-and-changing-market-relationships)
25. [Transaction costs, slippage and turnover](#25-transaction-costs-slippage-and-turnover)
26. [Short-selling availability and borrow costs](#26-short-selling-availability-and-borrow-costs)
27. [Portfolio risk and exposure constraints](#27-portfolio-risk-and-exposure-constraints)
28. [Backtesting methodology](#28-backtesting-methodology)
29. [Walk-forward and out-of-sample validation](#29-walk-forward-and-out-of-sample-validation)
30. [Overfitting, survivorship, look-ahead and leakage](#30-overfitting-survivorship-bias-look-ahead-bias-and-data-leakage)
31. [Performance measurement and risk analysis](#31-performance-measurement-and-risk-analysis)
32. [Implementation checklist](#32-implementation-checklist-for-future-work)
33. [Notation glossary](#33-notation-glossary)
34. [References](#34-references)
- [Appendix A: how the synthetic examples were generated](#appendix-a-how-the-synthetic-examples-were-generated)
- [Appendix B: verification notes and known limits](#appendix-b-verification-notes-and-known-limits-of-this-document)

---

## 1. Statistical arbitrage fundamentals

**Idea.** *Statistical arbitrage* ("stat arb") is a family of market-neutral equity strategies that

1. model the common (systematic) component of many stocks' returns,
2. isolate each stock's *residual* return (what is left after removing the common component),
3. bet that residuals which are unusually large will partly reverse, and
4. hold the bets in a diversified long/short portfolio constructed to have little exposure to the market, sectors and other broad factors.

The word "arbitrage" is loose. These are **statistical bets with positive expected value only if the model is right**, not riskless arbitrage. Profit comes from many small, weakly predictable, diversified bets. The central quantities are the residual signal's tiny predictive power, the portfolio's breadth, and the costs of trading.

**A heuristic for why breadth matters** (the "fundamental law of active management", Grinold and Kahn, 2000): the information ratio of a strategy is roughly

$$
\mathrm{IR}\;\approx\;\mathrm{IC}\times\sqrt{\mathrm{BR}}
$$

- $\mathrm{IC}$ (information coefficient): correlation between the signal and the subsequent return. In stat arb it is typically a few percent at most.
- $\mathrm{BR}$ (breadth): the number of *independent* bets per year.
- $\mathrm{IR}$: expected excess return per unit of risk.

**In plain English.** A very weak signal can still pay if it is applied to many independent bets. The warning built into the formula: "independent" bets are far fewer than the number of positions, because residuals share hidden factors and because positions are held over several days. And the formula ignores costs.

**Why a residual can mean-revert.** (i) Temporary price pressure from large orders or liquidity demands; (ii) short-horizon overreaction; (iii) relative mispricing between close substitutes. Published evidence on short-horizon reversal in stock returns goes back to Jegadeesh (1990) and Lehmann (1990); Lehmann's abstract reports that weekly reversal profits survived bid/ask spread and plausible cost adjustments *in his sample* and attributes them to the market for liquidity. Both papers study old samples, and the later literature shows the effect has weakened; the strategy must be re-tested rather than assumed.

**Why it can fail.** The same dynamics are exposed to: crowded positioning and forced unwinds (Khandani and Lo, 2011, document the unwinding of quantitative long/short equity portfolios in July-August 2007), changing correlation structure, costs that eat a thin edge, and news-driven residuals that do *not* revert.

**Evidence tag:** as a research area **[Established]**. Its profitability after realistic costs today is **not established** and must be tested, not assumed. The seeded simulation below is deliberately built so that the gross edge exists but is *not* large enough to survive a 5 bp trading cost: this is the point of Section 25.

---

## 2. Time-series versus cross-sectional statistical arbitrage

| | **Time-series** stat arb | **Cross-sectional** stat arb |
|---|---|---|
| Question asked of each stock | "Is this stock's residual unusual relative to **its own** history?" | "Is this stock's residual unusual relative to **other stocks today**?" |
| Typical statistic | Residual z-score or *s-score* from an Ornstein-Uhlenbeck fit (Section 15) | Rank or z-score of residuals across the universe on a date |
| Model of mean reversion | Explicit (half-life, equilibrium level per stock) | Implicit (relative ordering reverts) |
| Position | Long residual below its own mean, short above | Long the lowest-ranked, short the highest-ranked (relative to peers) |
| Needs | Stationarity of each residual series | Comparable residual scale across stocks |
| Typical risk | A stock's residual is a random walk (news) | The ranking is dominated by a common factor you failed to remove |
| Literature | Avellaneda and Lee (2010) use per-stock residual models | Short-horizon reversal sorts (Jegadeesh, 1990; Lehmann, 1990) |

In practice they overlap: a standardised residual signal is both "unusual versus its own history" and, once ranked across stocks, "unusual versus today's peers". Production systems usually standardise residuals per stock (time-series step), then rank or scale across the universe and neutralise exposures (cross-sectional step). The simulation in this document does exactly that.

**Assumptions and weaknesses.** Time-series: needs enough history per stock and assumes stable parameters. Cross-sectional: assumes the ranking carries information and is highly sensitive to the factor model that defines "residual".

---

## 3. Pairs trading versus multi-stock statistical arbitrage

Pairs trading ([PAIRS_TRADING.md](PAIRS_TRADING.md)) is the two-stock special case. The multi-stock version is a different engineering and risk problem, not a bigger pairs list.

| Aspect | Pairs trading | Multi-stock stat arb |
|---|---|---|
| What is modelled | One spread $y-\beta x$ between two stocks | Each stock's residual versus a *factor model* of the whole universe |
| Source of the "relationship" | Cointegration of two prices | Shared factors (market, sector, style, statistical) |
| Hedge | The hedge ratio $\beta$ | Factor exposures ($B^{\top}w=0$) plus sector and market constraints |
| Number of positions | 2 per pair | Tens to thousands |
| Diversification | Across a few pairs; idiosyncratic and sector risk remain | Across many residuals; common factors can be neutralised |
| Selection problem | Which pairs? (millions of candidates) | Which factor model, universe and residual horizon? |
| Statistical test used | Engle-Granger / Johansen on a pair | Factor-count tests, residual stationarity per stock |
| Dominant risk | Cointegration breakdown | Factor-model misspecification, crowding, costs and turnover |
| Portfolio math | Position sizing per pair | Covariance estimation, optimisation, exposure constraints |
| Costs | Per pair | Turnover across the whole book; borrow across many names |

**Important:** a pair is a *portfolio of two stocks with one exposure removed*. A basket-neutral residual portfolio is a pair generalised: instead of "stock A minus $\beta$ times stock B" you have "stock $i$ minus the part explained by many factors". The tools overlap (regression, mean-reversion modelling, Kalman filters), but this document concentrates on what changes with many stocks: **the covariance structure**.

---

## 4. Universe construction and liquidity screening

The universe determines what is tradeable before any model runs. A good model on an untradeable universe produces untradeable trades.

### 4.1 Screening criteria (illustrative; set from your own cost and capacity analysis)

| Screen | Purpose | Illustrative threshold |
|---|---|---|
| Listing / security type | Common stock on a major exchange; decide on ETFs, ADRs, REITs explicitly | e.g. primary US listings |
| Minimum price | Avoid very low-priced stocks (wide proportional spreads, borrow problems) | e.g. > $5 |
| Average daily dollar volume (ADV) | Executable size without large impact | e.g. > $10M |
| Market capitalisation | Limits microcap behaviour | e.g. > $1-2B |
| History length | Needs enough data for factor and residual estimation | e.g. ≥ 250 trading days |
| Borrow availability and cost | Short leg must be obtainable | Exclude names without borrow (Section 26) |
| Corporate events | Avoid pending mergers, spin-offs, delistings | Exclude flagged names |
| Data quality | Gaps, stale prices, bad ticks | Exclude or repair |

All thresholds are illustrative and must be set point-in-time (using only what was known on each date).

### 4.2 Liquidity and capacity: a worked example

If a stock's ADV is $20,000,000 and you cap participation at 5% of ADV, the largest position you will hold in that name is $1,000,000, whatever the signal says. The rule

$$
|w_i|\,V_{\text{capital}}\;\le\;p\cdot\mathrm{ADV}_i
$$

- $w_i$: portfolio weight in stock $i$ (fraction of capital).
- $V_{\text{capital}}$: capital.
- $p$: the participation cap (for example 0.05).
- $\mathrm{ADV}_i$: average daily dollar volume of stock $i$.

caps position size *and*, for the daily-turnover strategies below, the size you can trade per day. Strategy capacity is the capital at which the weakest liquidity constraint starts to bind.

### 4.3 Survivorship and point-in-time membership

The universe on each past date must be the stocks that existed and passed the screens **on that date**, including those later delisted, merged or bankrupt (Section 30). A universe built from today's index constituents is survivor-biased and inflates results.

### 4.4 Sector and size composition

Record sector and size mix of the universe. A universe dominated by one sector makes the "market" factor a disguised sector bet; a universe of tiny stocks makes the factor model a model of illiquid noise.

**Assumptions and weaknesses.** Screens are hard thresholds, so stocks near the cut-off flip in and out (turnover, boundary effects). Screening on liquidity biases toward large, well-covered stocks where residual reversal is weakest. Stricter screens reduce cost but also breadth.

---

## 5. Correlation and covariance matrices

### 5.1 Definitions

For $N$ stocks and $T$ daily returns, let $r_t\in\mathbb R^N$ be the return vector on day $t$ and $\bar r$ the sample mean.

$$
\hat\Sigma=\frac1{T-1}\sum_{t=1}^{T}(r_t-\bar r)(r_t-\bar r)^{\top},\qquad
\hat C_{ij}=\frac{\hat\Sigma_{ij}}{\sqrt{\hat\Sigma_{ii}\hat\Sigma_{jj}}}
$$

- $\hat\Sigma$ (covariance matrix, $N\times N$): entry $(i,j)$ says how stocks $i$ and $j$ move together, in return-variance units. The diagonal holds the variances.
- $\hat C$ (correlation matrix): the same, rescaled to lie between −1 and +1, with 1 on the diagonal.

Portfolio variance for weights $w$ is $w^{\top}\hat\Sigma w$ (Markowitz, 1952): risk depends on the *whole matrix*, not on individual volatilities.

![Correlation matrices](img/sa_01_correlation_matrices.png)

*Figure 1. Hypothetical / synthetic data (40 stocks, first 500 days). Left: the correlation matrix with stocks in arbitrary order looks like noise. Right: the same matrix sorted by sector shows four diagonal blocks of higher correlation. Average pairwise correlation: 0.43 overall; 0.56 within a sector; 0.39 across sectors. The structure is invisible until the stocks are grouped.*

### 5.2 The estimation problem

A sample covariance matrix has $N(N+1)/2$ distinct entries estimated from $N\times T$ observations. When the ratio $q=N/T$ is not small, the estimate is dominated by noise.

**Random-matrix benchmark.** For $N$ independent, unit-variance series observed $T$ times, the eigenvalues of the sample *correlation* matrix lie, in the large-sample limit, between

$$
\lambda_{\pm}=\bigl(1\pm\sqrt{q}\bigr)^{2},\qquad q=N/T
$$

(the Marchenko-Pastur distribution; reviewed for finance in Bouchaud and Potters, 2009, and applied to equity correlation matrices by Laloux, Cizeau, Bouchaud and Potters, 1999).

**Numerical examples.**

| $N$ | $T$ | $q=N/T$ | $\lambda_-$ | $\lambda_+$ |
|---|---|---|---|---|
| 40 | 500 | 0.08 | 0.514 | **1.646** |
| 100 | 250 | 0.40 | 0.135 | 2.665 |
| 500 | 500 | 1.00 | 0.000 | 4.000 |

**In plain English.** Even if stocks were completely unrelated, the sample correlation matrix would show eigenvalues spread between $\lambda_-$ and $\lambda_+$. Only eigenvalues clearly above $\lambda_+$ can be real structure. With $N=T$ some eigenvalues are exactly zero, so the matrix cannot be inverted, and anything that uses $\hat\Sigma^{-1}$ (mean-variance optimisation) amplifies noise. Laloux et al. conclude that blind use of empirical correlation matrices for risk management is doubtful.

### 5.3 Remedies

| Remedy | Idea | Tag |
|---|---|---|
| **Shrinkage** (Ledoit and Wolf, 2004) | Blend the sample matrix with a well-conditioned target: $\Sigma^{*}=\delta F+(1-\delta)\hat\Sigma$. Their linear shrinkage uses the identity as target and chooses $\delta$ to minimise expected quadratic loss | [Established] |
| **Factor-structured covariance** | $\Sigma=B\Sigma_fB^{\top}+D$ (Section 11): few parameters, always invertible | [Established] |
| **Eigenvalue clipping** | Replace eigenvalues below $\lambda_+$ by their average; keep the rest | [Common practice] (see Bouchaud and Potters, 2009) |
| **Exponentially weighted estimation** | Weight recent observations more | [Common practice] |
| **Longer history** | Increase $T$; but relationships drift (Section 24) | trade-off |

### 5.4 Assumptions and weaknesses

- Correlations are not constant: they typically rise in market stress, exactly when diversification is needed.
- Outliers and fat tails distort sample correlations; robust estimators help.
- Correlation is a linear, contemporaneous measure; it says nothing about lead-lag or mean reversion (see [PAIRS_TRADING.md](PAIRS_TRADING.md), Section 2, for why correlation does not imply cointegration).
- Asynchronous prices (non-overlapping trading hours, stale quotes) bias correlations downward.

---

## 6. Stationarity and mean reversion

Everything in this strategy rests on the claim that *some quantity is mean-reverting*. In multi-stock stat arb that quantity is the **cumulative residual** of each stock (Section 7), not the stock price.

The theory is the same as for pairs: a series is stationary if its mean and variance are time-invariant; prices are typically I(1); a stationary AR(1) has $|\phi|<1$ with half-life $\ln 2/(-\ln\phi)$; the augmented Dickey-Fuller test is the standard unit-root test with MacKinnon critical values. These are derived in [PAIRS_TRADING.md](PAIRS_TRADING.md), Sections 3, 4 and 13, and are not repeated.

**What is different here.**

1. There are hundreds of residual series to test, so the multiple-testing problem is more severe: at the 5% level, about one residual in twenty will look stationary by chance.
2. A *cumulative residual* is only meaningful if the factor model is right. An omitted factor leaves a random-walk component inside the "residual" and the series will look non-stationary.
3. Estimated half-lives are noisy. With a 60-day window, the AR(1) coefficient of a pure random walk is typically estimated well below 1 (the known small-sample bias of AR(1) estimates), so a naive filter will accept noise as "mean-reverting".

**Assumptions and weaknesses.** The usual stationarity tests have low power on windows of 60-250 days. Treat per-stock mean-reversion parameters as noisy estimates and prefer to shrink them toward cross-sectional averages.

---

## 7. Residual returns and residual modelling

### 7.1 Decomposition

Each stock's return is split into a systematic part, explained by factors, and a residual:

$$
r_{i,t}=\alpha_i+\sum_{k=1}^{K}\beta_{ik}\,f_{k,t}+\varepsilon_{i,t}
$$

- $r_{i,t}$: return of stock $i$ on day $t$.
- $f_{k,t}$: return of factor $k$ (market, sector, style or statistical factor).
- $\beta_{ik}$: stock $i$'s exposure (loading) to factor $k$.
- $\alpha_i$: constant part (usually set near zero for daily data).
- $\varepsilon_{i,t}$: the **residual return**: the part not explained by the factors. This is the stock-specific component the strategy trades.

**In plain English.** On a day when the market rises 1% and a stock with market beta 1.2 rises 1.5% while its sector explains 0.1%, the residual is $1.5-1.2-0.1=0.2\%$.

### 7.2 Why the cumulative residual

A residual return has little memory. The object that may mean-revert is the **cumulative residual** (a "residual price", Avellaneda and Lee, 2010)

$$
X_{i,t}=\sum_{s\le t}\varepsilon_{i,s}
$$

If $X_{i,t}$ is stationary, large positive values tend to be followed by negative residual returns. Modelling it as an Ornstein-Uhlenbeck / AR(1) process gives an equilibrium level, a speed and a standardised distance (the *s-score*, Section 15).

### 7.3 What residual returns look like

![Residual distribution](img/sa_04_residual_distribution.png)

*Figure 2. Hypothetical / synthetic data (residuals from a market + sector regression, 40 stocks, 1,250 days, standardised per stock). The simulation's shocks are fat-tailed (Student-t with 5 degrees of freedom). Excess kurtosis is 2.46 (a normal distribution has 0). The share of residuals beyond ±3 standard deviations is 0.76% versus 0.27% under a normal distribution: about 2.8 times as many "extreme" events. Mean lag-1 autocorrelation of residual returns is −0.007, essentially zero: the mean-reverting component is small relative to the noise.*

**Consequences.**

- A fixed "|z| > 2 or 3" threshold generates more events than a normal table predicts (Section 16.4).
- Weak lag-1 autocorrelation is not evidence of no edge: reversal can sit in the *cumulative* residual over many days while single-day autocorrelation looks negligible. But it does warn that the edge is small.

### 7.4 Ways to model the residual

| Model | Description | Tag |
|---|---|---|
| Plain standardised residual | $\varepsilon_{i,t}/\hat\sigma_{\varepsilon,i}$: today's residual in standard-deviation units | [Common practice] |
| OU / AR(1) on $X_{i,t}$ | Gives equilibrium mean, mean-reversion speed, and the s-score | [Established] (Avellaneda and Lee, 2010) |
| Multi-day residual (e.g. 1-week sum) | Targets reversal at the weekly horizon | [Common practice] |
| State-space / Kalman | Time-varying parameters (Section 22) | [Common practice] |
| ML on residual histories | Learned signal (Section 23) | [Experimental] |

**Assumptions and weaknesses.** The residual is only as good as the factor model: omitted factors leak into it (Section 11). Residual volatility changes through time and with news; a constant-volatility assumption mis-scales signals around earnings. Residual returns are fat-tailed.

---

## 8. Principal Component Analysis (PCA)

**Evidence tag: [Established]** (Hotelling, 1933, for the method as usually named; Jolliffe, 2002, for a standard textbook treatment; Connor and Korajczyk, 1986, and Avellaneda and Lee, 2010, for its use to extract asset-pricing factors from returns).

### 8.1 What PCA does

PCA finds new variables ("principal components") that are linear combinations of the original return series such that:

1. the first component captures the largest possible share of total variance,
2. each next component captures the most remaining variance subject to being uncorrelated with the earlier ones.

**In plain English.** If 40 stocks mostly move together, PCA discovers a single "everything moves up and down" direction (the market) and then the next-biggest independent patterns (for example "sector A versus sector B"). The first few components summarise the common movement; what is left is stock-specific.

### 8.2 Procedure

1. **Standardise** each stock's returns (subtract mean, divide by standard deviation) so PCA works on the **correlation matrix** $C$ and no stock dominates because of high volatility. Let $z_t$ be the standardised return vector on day $t$.
2. **Eigendecompose** $C=V\Lambda V^{\top}$ (Section 9).
3. **Order** eigenvalues $\lambda_1\ge\lambda_2\ge\dots$ and keep the first $k$ columns $V_k$.
4. **Factor returns:** $F_t=V_k^{\top}z_t$ ($k$ numbers per day).
5. **Reconstruct:** $\hat z_t=V_kF_t$, and **residual:** $z_t-\hat z_t$ (or regress each stock on the $k$ factor series).

### 8.3 A two-stock example by hand

For two standardised stocks with correlation 0.6:

$$
C=\begin{pmatrix}1&0.6\\0.6&1\end{pmatrix},\qquad
\det(C-\lambda I)=(1-\lambda)^2-0.36=0\;\Rightarrow\;\lambda=1\pm0.6 .
$$

So $\lambda_1=1.6$, $\lambda_2=0.4$. The eigenvectors are $v_1=(1,1)/\sqrt2=(0.7071,0.7071)$ ("both move together") and $v_2=(-1,1)/\sqrt2$ ("one up, the other down"). Explained variance is $1.6/2=80\%$ and $0.4/2=20\%$.

### 8.4 A six-stock example (toy numbers)

*Hypothetical universe: stocks A1, A2, A3 in sector A and B1, B2, B3 in sector B. Market betas $(1.2,1.0,0.8,1.1,0.9,1.0)$; unit loading on the own-sector factor; daily factor volatilities 1.0% (market) and 0.6% (each sector); idiosyncratic volatilities $(1.2,1.0,1.4,1.0,1.3,1.1)\%$. Total daily stock volatilities: $(1.80,1.54,1.72,1.60,1.69,1.60)\%$.*

Correlation matrix (computed from the factor structure):

| | A1 | A2 | A3 | B1 | B2 | B3 |
|---|---|---|---|---|---|---|
| A1 | 1.000 | 0.564 | 0.426 | 0.457 | 0.355 | 0.416 |
| A2 | 0.564 | 1.000 | 0.439 | 0.447 | 0.346 | 0.406 |
| A3 | 0.426 | 0.439 | 1.000 | 0.319 | 0.248 | 0.290 |
| B1 | 0.457 | 0.447 | 0.319 | 1.000 | 0.498 | 0.568 |
| B2 | 0.355 | 0.346 | 0.248 | 0.498 | 1.000 | 0.465 |
| B3 | 0.416 | 0.406 | 0.290 | 0.568 | 0.465 | 1.000 |

Eigenvalues: $3.097,\;0.915,\;0.591,\;0.537,\;0.435,\;0.425$ (they sum to 6, the trace). Explained variance: $51.6\%,\;15.2\%,\;9.8\%,\;9.0\%,\;7.3\%,\;7.1\%$; cumulative $51.6\%,\;66.9\%,\;76.7\%$ for the first three.

First three eigenvectors (columns of $V$):

| | PC1 | PC2 | PC3 |
|---|---|---|---|
| A1 | 0.429 | 0.297 | −0.438 |
| A2 | 0.426 | 0.335 | −0.395 |
| A3 | 0.346 | 0.585 | 0.710 |
| B1 | 0.441 | −0.311 | −0.044 |
| B2 | 0.381 | −0.476 | 0.380 |
| B3 | 0.419 | −0.367 | −0.037 |

**Reading it.** PC1 has all positive loadings of similar size: the **market** component. PC2 is positive for sector A and negative for sector B: **sector A versus sector B**. PC3 mixes within-sector differences and is not cleanly interpretable, as often happens with small samples and uneven idiosyncratic noise.

**Factor returns and residuals for one day.** Daily returns $(1.2,0.4,-0.6,1.5,2.0,0.8)\%$, standardised: $z=(0.667,0.260,-0.349,0.936,1.183,0.499)$.

- Factor values: $F_1=\sum_iv_{i1}z_i=1.348$; $F_2=-0.956$; $F_3=-0.253$.
- Reconstruction $\hat z=V_3F$: $(0.405,0.354,-0.272,0.903,0.872,0.925)$.
- Residual (in standard-deviation units) $z-\hat z$: $(0.262,-0.093,-0.077,0.033,0.310,-0.426)$; converted back to returns: $(0.47,-0.14,-0.13,0.05,0.52,-0.68)\%$.

So after removing three statistical factors, B3 was 0.68% *lower* than the common movement would predict and B2 was 0.52% *higher*. These residuals are the raw material of the signal.

### 8.5 Assumptions and weaknesses

- **Linear and second-moment only.** PCA uses correlations; it sees nothing nonlinear.
- **Instability.** Estimated components rotate over time, especially components 2 onward; eigenvectors with close eigenvalues are not individually identified.
- **Interpretability.** Components are mathematical, not economic; labels like "market" and "sector A versus B" are *interpretations* of loadings.
- **Number of components must be chosen** (Section 10).
- **Look-ahead trap.** Fitting PCA on the whole sample and then "trading" inside it leaks future information (Section 30).
- **Dominance of high-variance names** if applied to covariance (not correlation) matrices.

---

## 9. Eigenvalues and eigenvectors

### 9.1 Definition

For a symmetric matrix $C$, an **eigenvector** $v$ and **eigenvalue** $\lambda$ satisfy

$$
Cv=\lambda v .
$$

**In plain English.** Multiplying $C$ by its eigenvector does not rotate it, it only stretches it by $\lambda$. For a correlation matrix, $\lambda$ is the variance carried by the direction $v$.

### 9.2 Spectral decomposition

A symmetric matrix can be written

$$
C=V\Lambda V^{\top}=\sum_{j=1}^{N}\lambda_j\,v_jv_j^{\top},\qquad V^{\top}V=I,\quad \Lambda=\operatorname{diag}(\lambda_1,\dots,\lambda_N)
$$

- $V$: orthonormal matrix whose columns are the eigenvectors (the directions).
- $\Lambda$: diagonal matrix of eigenvalues (the variance along each direction).
- Orthonormality $V^{\top}V=I$: the directions are uncorrelated and have unit length.

Key facts used in the document:

- **Trace:** $\sum_j\lambda_j=\operatorname{tr}(C)=N$ for a correlation matrix. So $\lambda_j/N$ is the share of total variance explained by component $j$.
- **Largest eigenvalue and the market.** If all pairwise correlations were equal to $\bar\rho$, then $\lambda_1=1+(N-1)\bar\rho$ and the remaining $N-1$ eigenvalues equal $1-\bar\rho$. For the 40-stock simulation $\bar\rho=0.43$ gives $\lambda_1\approx 1+39\times0.43=17.8$; the estimated $\lambda_1$ is 17.94 (Figure 3).
- **Condition number** $\lambda_{\max}/\lambda_{\min}$: large values mean the matrix is nearly singular and its inverse is unstable. For the six-stock toy it is 7.3; for large $N$ with few observations it can be enormous.
- **Sign ambiguity:** $v$ and $-v$ are equally valid; loadings are interpreted up to sign.

### 9.3 Assumptions and weaknesses

Eigen-decomposition of a *sample* matrix is only as reliable as the matrix (Section 5.2). Eigenvalues close together produce eigenvectors that are poorly determined and unstable from one window to the next, so portfolios built on them can change sharply for no economic reason.

---

## 10. Explained variance and factor extraction

### 10.1 Explained variance

$$
\text{explained variance ratio of component }j=\frac{\lambda_j}{\sum_{m}\lambda_m},\qquad
\text{cumulative}(k)=\frac{\sum_{j\le k}\lambda_j}{\sum_m\lambda_m}
$$

### 10.2 How many factors?

| Rule | Description | Tag |
|---|---|---|
| **Scree / elbow** | Look for a sharp drop in eigenvalues | [Common practice], subjective |
| **Random-matrix edge** | Keep components with $\lambda_j>\lambda_+=(1+\sqrt{N/T})^2$ (Section 5.2) | [Established] (Laloux et al., 1999; Bouchaud and Potters, 2009) |
| **Information criteria for factor number** | Penalised-fit criteria that consistently estimate the number of factors in large panels (Bai and Ng, 2002) | [Established] |
| **Cumulative variance threshold** (e.g. 50-60%) | Simple, arbitrary | [Common practice] |
| **Out-of-sample usefulness** | Choose $k$ by how well the residual signal performs on held-out data | [Established], needs care (Section 29) |

![PCA explained variance](img/sa_02_pca_explained_variance.png)

*Figure 3. Hypothetical / synthetic data (40 stocks, first 500 days; $N/T=0.08$; random-matrix upper edge 1.646). Left: eigenvalues; the first is 17.94 (the market) and four more (2.55, 2.18, 2.00, 1.69) exceed the noise edge; the sixth is 0.65, below it. Right: cumulative explained variance: 44.8% from component 1 alone, 65.9% from the five above the edge.*

**What the figure teaches.** The simulation was built with six true factors: the market, four sector factors and one style factor. Only **five** exceed the random-matrix edge. The style factor is too weak relative to the noise to be separated from it; its effect stays in the residual. This is typical: **a statistical factor model recovers the strongest structure, not all of it.**

**Factor extraction.** After choosing $k$, factor returns are $F_t=V_k^{\top}z_t$ and loadings are the corresponding eigenvector entries (scaled by $\sqrt{\lambda_j}$ if one wants loadings in correlation units).

### 10.3 Assumptions and weaknesses

- Choice of $k$ materially changes the residual: too few factors leave systematic risk in the "residual" (it will not mean-revert and hedges will be wrong); too many absorb genuine stock-specific reversal and discard signal.
- Different windows give different $k$; refitting changes factor definitions over time.
- A statistical factor can be a mixture of several economic factors, so exposure limits expressed in economic terms (sector, size) are not directly controlled by it.

---

## 11. Statistical factor models

### 11.1 Model

Stacking stocks, the factor model of Section 7.1 is

$$
r_t=\alpha+Bf_t+\varepsilon_t,\qquad
\mathbb E[\varepsilon_t]=0,\quad \operatorname{Cov}(f_t,\varepsilon_t)=0,\quad \operatorname{Cov}(\varepsilon_t)=D
$$

so the covariance of returns is

$$
\boxed{\Sigma=B\,\Sigma_f\,B^{\top}+D}
$$

- $B$: $N\times K$ matrix of factor loadings.
- $\Sigma_f$: $K\times K$ covariance of the factors.
- $D$: diagonal matrix of residual (idiosyncratic) variances. Diagonal means residuals are assumed uncorrelated across stocks.

**In plain English.** Instead of estimating $N(N+1)/2$ numbers, estimate $NK$ loadings, $K(K+1)/2$ factor covariances and $N$ residual variances. The covariance matrix is automatically invertible and its structure is interpretable.

### 11.2 Statistical versus fundamental versus hybrid

| Type | Factors come from | Strength | Weakness | Tag |
|---|---|---|---|---|
| **Statistical** (PCA / factor analysis) | The return data themselves | No need to specify factors; captures what actually co-moves | Uninterpretable; unstable; needs $T$ large | [Established] (Connor and Korajczyk, 1986) |
| **Time-series / observable** (market, sector ETFs, style portfolios) | Observed portfolio returns | Interpretable; stable; directly hedgeable | May miss factors you did not think of | [Established] (Fama and French, 1993 for the three-factor example) |
| **Fundamental / cross-sectional** | Firm characteristics (size, book-to-market, industry) | Interpretable exposures from data | Needs high-quality characteristic data | [Common practice] |
| **Hybrid** | Mix | Practical | Complexity | [Common practice] |

Avellaneda and Lee (2010) test two ways of defining the residual: PCA factors and regressions on sector ETFs. In the six-stock sense of Section 8, the first corresponds to using $V_k^{\top}z$ as factors and the second to the market-and-sector regression of Section 13.

### 11.3 Do the two methods agree? (synthetic check)

On the first 500 days of the simulation, residuals from a 5-component PCA model and from a market + own-sector regression were compared stock by stock: the mean correlation between the two residual series is **0.94** (minimum 0.76). Both approaches isolate largely the same stock-specific component, but they are not identical, and the disagreement is a measure of *model uncertainty in the residual*.

### 11.4 Assumptions and weaknesses

- **Residual cross-correlation:** if residuals are correlated (omitted factors), $D$ is not diagonal and portfolio risk is understated.
- **Constant loadings:** loadings drift; static estimates go stale (Section 22).
- **Linearity:** nonlinear dependence (for example higher correlation in crashes) is not captured.
- **Number of factors $K$ is uncertain** (Section 10.2).
- Factor-model covariances understate tail dependence.

---

## 12. Market, sector and style factors

**Evidence tag: [Established]** for market, size, value factors (Fama and French, 1993); sector classification and other style factors are **[Common practice]**.

| Factor family | Examples | Role in stat arb |
|---|---|---|
| **Market** | Equal- or cap-weighted average return of the universe | Largest source of common variance; first PCA component |
| **Sector / industry** | GICS sectors, industry groups, or sector ETF returns | Second-largest block; sets the structure seen in Figure 1 |
| **Style** | Size (market cap), value (book-to-market), momentum, volatility, quality, liquidity | Systematic return premia that can dominate a residual if not neutralised |
| **Statistical** | PCA components | Capture whatever the others miss |

Fama and French (1993) document market, size and book-to-market factors for stocks (they also test bond-market factors). A stat-arb residual that has not been orthogonalised to style factors can be a disguised style bet: for example "buy the stocks that fell most this week" is often "buy small, volatile, illiquid stocks".

**Practical points.**

- Define sector factors **net of the market** (sector average minus market average) so the factors are close to orthogonal and loadings are interpretable.
- A stock's own return is part of its sector average; with few stocks per sector this creates a mechanical bias in the sector loading (the simulation has 10 per sector and shares this weakness). Leave-one-out sector averages or an external ETF avoid it.
- Style factors should be built point-in-time; characteristic data are often reported with a lag.

**Assumptions and weaknesses.** Sector classifications are discrete and slow to update (conglomerates, business-mix changes); factors are definitional choices, and different but equally reasonable choices give different residuals.

---

## 13. Regression-based factor decomposition

### 13.1 Time-series regression

For each stock $i$, on a rolling window of $W$ days:

$$
r_{i,t}=\beta_{i}\,m_t+\gamma_{i}\,g_{k(i),t}+\varepsilon_{i,t}
$$

- $m_t$: market factor return (here the equal-weighted average of all stocks).
- $g_{k(i),t}$: the return of stock $i$'s sector $k(i)$ in excess of the market.
- $\beta_i,\gamma_i$: estimated market and sector loadings.

OLS gives $\hat\theta_i=(D^{\top}D)^{-1}D^{\top}r_i$ with $D=[m\;\;g]$. Residuals $\hat\varepsilon_i=r_i-D\hat\theta_i$.

### 13.2 A worked regression (toy numbers, daily returns in %)

| Day | market $m$ | sector $g$ | stock $r$ |
|---|---|---|---|
| 1 | 0.8 | 0.3 | 1.46 |
| 2 | −1.2 | −0.2 | −1.94 |
| 3 | 0.5 | −0.5 | 0.20 |
| 4 | 0.3 | 0.6 | 1.21 |
| 5 | −0.6 | 0.1 | −0.82 |
| 6 | 1.1 | −0.4 | 1.22 |
| 7 | −0.4 | 0.5 | −0.13 |
| 8 | 0.2 | −0.3 | −0.16 |

(The stock was generated as $1.2m+1.0g+$ noise.) Normal equations:

$$
D^{\top}D=\begin{pmatrix}4.19&-0.35\\-0.35&1.25\end{pmatrix},\qquad
D^{\top}r=\begin{pmatrix}5.813\\0.865\end{pmatrix}
\;\Rightarrow\;
\hat\theta=(D^{\top}D)^{-1}D^{\top}r=\begin{pmatrix}1.480\\1.106\end{pmatrix}.
$$

Estimated market beta 1.48 and sector loading 1.11, versus true 1.2 and 1.0: **even in a clean toy with 8 observations the loadings are off by 20-25%**. $R^2=0.995$. Residuals $(-0.056,0.057,0.013,0.102,-0.043,0.035,-0.091,-0.124)\%$; residual standard deviation (denominator $8-2=6$): $0.085\%$.

*Cumulative residual path:* $(-0.056,\,0.001,\,0.015,\,0.117,\,0.074,\,0.109,\,0.018,\,-0.107)$. This $X_t$ is what the OU model of Section 15 is fitted to.

### 13.3 Variance decomposition

Sequential $R^2$ splits each stock's variance into market, sector and residual shares: market $R^2_1$; incremental sector $R^2_2-R^2_1$; residual $1-R^2_2$.

![Factor decomposition](img/sa_03_factor_decomposition.png)

*Figure 4. Hypothetical / synthetic data. Left: schematic of the decomposition (a stock's return is built from market, sector and style components plus a residual). Right: variance shares for each of the 40 simulated stocks from a market + sector regression over the first 500 days. Averages: market 44.8%, sector 16.2%, residual 39.0% (the residual here still contains the style factor).*

**What to notice.** More than half of each stock's variance is common (market + sector); the residual is only ~39% of variance, and the *mean-reverting part* of the residual is smaller still (about 20% of residual variance in this simulation, Appendix A). The tradeable signal is a small slice of a small slice, which is why costs matter so much.

### 13.4 Assumptions and weaknesses

- OLS betas are noisy: the standard error of a beta falls only with $\sqrt W$. Residuals inherit the error: a beta that is wrong by 0.1 leaves 0.1 times the market move inside the "residual".
- Betas change over time; long windows go stale, short windows are noisy (trade-off; Kalman filters in Section 22).
- Overlapping/collinear regressors (market and sector averages both contain the stock) bias loadings.
- Intercept handling and non-synchronous returns affect estimates.

---

## 14. Market and sector neutrality

### 14.1 Why neutrality

A residual signal only pays if the portfolio's profit comes from the residuals. If the portfolio is, say, net short 16% of capital in beta-weighted terms, a rising market will cost money whatever the residuals do. **Neutrality removes known exposures so that profit and loss reflect the signal.**

| Neutrality | Constraint | Removes |
|---|---|---|
| **Dollar neutral** | $\sum_iw_i=0$ | Net cash exposure |
| **Market (beta) neutral** | $\sum_iw_i\hat\beta_i=0$ | Sensitivity to the market factor |
| **Sector neutral** | $\sum_{i\in k}w_i=0$ for each sector $k$ (implies dollar neutral) | Net sector bets |
| **Factor neutral** | $B^{\top}w=0$ | Exposure to all modelled factors (style, statistical) |

### 14.2 Neutralisation by projection

Stack the constraints as rows of a matrix $C$ ($m\times N$) so that neutrality means $Cw=0$. Given raw weights $w^{\text{raw}}$ (for example proportional to −s-score), the closest neutral weight vector (in the sense of minimising $\lVert w-w^{\text{raw}}\rVert^2$ subject to $Cw=0$) is

$$
\boxed{w^{\perp}=\bigl(I-C^{\top}(CC^{\top})^{-1}C\bigr)\,w^{\text{raw}}}
$$

- $C^{\top}(CC^{\top})^{-1}C$: the projection onto the span of the constraint vectors.
- $w^{\perp}$: raw weights with the constrained exposures removed. It satisfies $Cw^{\perp}=0$ exactly.

### 14.3 Worked example (toy numbers)

Universe of Section 8.4. Residual s-scores (Section 15): $s=(1.8,-0.4,-1.2,0.9,2.1,-1.5)$ for $(A1,\dots,B3)$. Raw contrarian weights $w^{\text{raw}}=-s=(-1.8,0.4,1.2,-0.9,-2.1,1.5)$ (sum of absolute values 7.9).

*Exposures of the raw book (unscaled):* market beta $\sum w_i\beta_i=-2.18$; sector A net $=-0.2$; sector B net $=-1.5$.

Constraints: $C$ has three rows: the beta vector $(1.2,1.0,0.8,1.1,0.9,1.0)$, indicator of sector A, indicator of sector B. Projection gives

$$
w^{\perp}=(-0.773,\;0.467,\;0.307,\;0.080,\;-2.080,\;2.000),
$$

with $\sum w\beta=0$, sector A net $=0$, sector B net $=0$ (to rounding). Scaling to gross exposure 1 (divide by $\sum|w^{\perp}|=5.707$):

| | A1 | A2 | A3 | B1 | B2 | B3 |
|---|---|---|---|---|---|---|
| Neutral weight (% of capital) | −13.5 | +8.2 | +5.4 | +1.4 | −36.5 | +35.1 |

Long 50.0%, short 50.0%, gross 100%, beta exposure $\approx0$.

**Observations.**

- Neutralisation *changed the trade*. B1 had a raw weight of −0.9 (short) but ends slightly **long** (+1.4%): it is being used as a hedge for the sector and beta constraints. Signals do not survive neutrality unchanged.
- The neutral book points in a similar but not identical direction to the raw book (cosine similarity 0.87): part of the signal was traded away for neutrality.
- The neutral book is *concentrated*: B2 and B3 carry 71.5% of gross (Section 27).

### 14.4 Synthetic demonstration over time

![Portfolio exposures](img/sa_06_portfolio_exposures.png)

*Figure 5. Hypothetical / synthetic data (40 stocks). Left: neutralised stock weights on day 500 (colour = sector); maximum single position 9.2% of capital. Middle: net sector and beta exposure on day 500 with and without neutralisation; unneutralised: market-beta exposure −16.0% of capital and sector nets between −2.7% and −10.2%; neutralised: beta −0.5% and sector nets zero. Right: the estimated market-beta exposure through time: unneutralised, it wanders, reaching 62% of capital in absolute value (standard deviation 17.9%); neutralised, it stays within ±1.4% (standard deviation 0.23%).*

Neutralisation also reduces risk: across 20 simulated universes the average annualised volatility is 3.3% for the neutralised book versus 5.3% for the unneutralised one (Section 28).

### 14.5 Assumptions and weaknesses

- Neutrality is *relative to estimated betas*, so it is only as good as the estimates: a 0.1 beta error on a $0.5$ long book leaves 5% of capital in market exposure.
- Betas move; weights must be re-projected as betas update, which costs turnover.
- Exact neutrality is not free: it reduces signal alignment and forces concentration (Section 14.3).
- Neutrality to modelled factors says nothing about unmodelled ones (crowding, liquidity, momentum, shorting costs).
- Constraints interact with practical limits (borrow, position caps): imposing caps after projecting breaks neutrality unless it is re-solved.

---

## 15. Residual Z-score calculations

Three related statistics are used; define them clearly because "z-score" is overloaded.

### 15.1 Simple standardised residual

$$
z_{i,t}=\frac{\varepsilon_{i,t}}{\hat\sigma_{\varepsilon,i}}
$$

- $\varepsilon_{i,t}$: today's residual return; $\hat\sigma_{\varepsilon,i}$: its standard deviation over a window.

Example: residual +1.8%, residual standard deviation 1.0% gives $z=1.8$.

### 15.2 Cross-sectional z-score

On a given day, standardise residuals across stocks:

$$
z^{\text{cs}}_{i,t}=\frac{\varepsilon_{i,t}-\bar\varepsilon_t}{\operatorname{sd}_t(\varepsilon)}
$$

Example: residuals $(2.1,-0.5,0.3,-1.2,0.8,-1.5)\%$ have mean $0.00\%$ and sample standard deviation $1.348\%$ (denominator $n-1=5$), so

$$
z^{\text{cs}}=(1.558,\;-0.371,\;0.223,\;-0.891,\;0.594,\;-1.113).
$$

### 15.3 The s-score (cumulative residual, OU model)

*(The name "s-score" is that used by Avellaneda and Lee, 2010; the details below follow the general approach and are illustrative; their exact implementation differs.)*

1. Over the last $L$ days, build the cumulative residual $X_t=\sum_{s\le t}\varepsilon_s$.
2. Fit an AR(1): $X_{t+1}=a+b\,X_t+\zeta_{t+1}$.
3. Derive

$$
\kappa=-\frac{\ln b}{\Delta t},\qquad
m=\frac{a}{1-b},\qquad
\sigma_{\text{eq}}=\frac{\sigma_\zeta}{\sqrt{1-b^{2}}},\qquad
\boxed{\,s=\frac{X_T-m}{\sigma_{\text{eq}}}\,}
$$

- $b$: AR(1) coefficient ($0<b<1$ for mean reversion).
- $\kappa$: mean-reversion speed per year ($\Delta t=1/252$): large $\kappa$ = fast reversion.
- $m$: equilibrium level of the cumulative residual.
- $\sigma_\zeta$: standard deviation of the AR(1) innovation $\zeta$.
- $\sigma_{\text{eq}}$: standard deviation of $X$ around $m$ in equilibrium.
- $s$: how many equilibrium standard deviations the cumulative residual is from its mean.

**Worked example (toy numbers).** Fitted $a=0.0004$, $b=0.93$, $\sigma_\zeta=0.006$; current $X_T=0.031$.

- $m=0.0004/(1-0.93)=0.005714$.
- $\sigma_{\text{eq}}=0.006/\sqrt{1-0.93^2}=0.006/\sqrt{0.1351}=0.016324$.
- $s=(0.031-0.005714)/0.016324=\mathbf{1.549}$.
- $\kappa=-\ln0.93\times252=18.3$ per year; half-life $=\ln 2/(-\ln0.93)=9.55$ days.

**In plain English.** The stock's accumulated stock-specific gain is 1.55 equilibrium standard deviations above where the model says it "should" sit, and it should revert with a half-life of about 9.6 days. The contrarian trade is to short the residual.

**A mean-reversion filter.** Require $b$ below some limit, for instance $b<e^{-8.4/252}=0.967$ (a half-life under about 21 days; $b=0.97$ corresponds to a 22.8-day half-life). Without it the model trades random walks.

![Residual s-score](img/sa_05_residual_zscore.png)

*Figure 6. Hypothetical / synthetic data. The s-score of one simulated stock through time, from a rolling 60-day OU fit on residuals of a rolling 120-day market + sector regression; dashed lines: dead band ±0.75 (grey), ±2 (green), ±3 (red). The score exceeds ±2 on only 0.97% of days for this stock.*

### 15.4 Assumptions and weaknesses

- **Estimation noise:** an AR(1) fitted on 60 points is a noisy estimate of $b$ (and biased downward for near-random walks), so the s-score has estimation error that the formula ignores.
- **Equilibrium shift:** $m$ is re-estimated on a window; a persistent shift is "normalised away".
- **Regression window interplay:** residuals depend on the factor betas, which depend on the same window.
- **Gaussian assumption:** with fat-tailed residuals, thresholds in standard-deviation units do not correspond to normal tail probabilities.
- **Scale comparability:** a given $s$ in a high-residual-volatility name and in a low-volatility name carry different dollar edges (Section 20).

---

## 16. Multi-stock signal generation

### 16.1 From residual statistics to a signal

A signal is a number per stock per day that is meant to be proportional to expected residual return. Common forms:

| Signal | Formula | Notes |
|---|---|---|
| **Contrarian s-score** | $\alpha_i=-s_i$ | Section 15.3 |
| **Dead-banded** | $\alpha_i=-s_i$ if $|s_i|>d$, else 0 | Cuts turnover from noise near zero |
| **Clipped** | $\alpha_i=-\operatorname{clip}(s_i,-c,c)$ | Limits influence of extreme values (which may be news) |
| **Volatility-scaled** | $\alpha_i=-s_i\,\hat\sigma_{\varepsilon,i}$ | Proportional to an expected-return estimate |
| **Multi-horizon** | blend of 1-day, 1-week, 1-month reversal | Spread across speeds |
| **Combined with other alphas** | weighted sum of reversal, momentum, quality … | Each must be neutralised and tested |

### 16.2 Combining signals

$$
\alpha_i=\sum_j\omega_j\,\tilde a_{ij}
$$

with each component $\tilde a_{ij}$ standardised cross-sectionally and weights $\omega_j$ chosen on past data. Correlated signals add less than they appear to; adding signals multiplies the number of tunable choices (Section 30).

### 16.3 Information coefficient

$$
\mathrm{IC}_t=\operatorname{corr}_i\bigl(\alpha_{i,t},\,r^{\text{resid}}_{i,t+1}\bigr)
$$

where $r^{\text{resid}}_{i,t+1}$ is the next-period residual return. The mean IC and its stability measure signal quality. IC is only meaningful for *residual* (or at least factor-neutral) returns; correlating a signal with raw returns mixes in factor effects.

### 16.4 Why a statistically unusual residual is not automatically a trading opportunity

This is the central practical lesson of the strategy.

1. **It may be news.** A genuine information shock (earnings, a legal ruling, a downgrade) moves the *fundamental* value. The residual is then *permanent*; fading it loses money. The model cannot distinguish news from liquidity pressure by statistics alone.
2. **The factor model may be wrong.** If an omitted factor moved (an industry theme, a style factor), the "unusual residual" is systematic and shared by many stocks: it will not revert and will correlate across your positions.
3. **Estimation error.** A beta error of 0.1 leaves 0.1 × the market move inside the residual (Section 13.4).
4. **The size of the expected reversal is small relative to costs.** The residual's expected reversal is the edge; the cost to trade it, plus borrow, may be larger (Section 25: break-even cost in the simulation is 3.4 bp per dollar traded).
5. **Extreme values occur often by chance.** With fat tails, about 0.76% of residual observations lie beyond 3 standard deviations in the simulation (0.27% for a normal). In a universe of 1,000 stocks that is **about 7.6 "3-sigma" events per day** from noise alone (2.7 if residuals were normal). Most are not opportunities.
6. **It may be untradeable.** The unusual print may be in an illiquid, hard-to-borrow or wide-spread stock (Sections 4, 25, 26).
7. **Crowding.** Many participants trade the same reversal; unwinds can move residuals further before they revert (Khandani and Lo, 2011).
8. **Regime change.** Relationships that held in the estimation window may not hold in the trading window (Section 24).
9. **Compensation for risk.** Reversal profits may partly be a premium for providing liquidity, i.e. earned *for bearing risk*, not riskless (Lehmann's abstract frames weekly reversals as reflecting inefficiency in the market for liquidity).

A statistically unusual residual is a *candidate*; it becomes a trade only if expected reversal exceeds expected costs and the position fits the risk limits.

### 16.5 Assumptions and weaknesses

Signals assume stable, linear, mean-reverting residual behaviour. Parameter choices (windows, dead band, clip level, filter) are all degrees of freedom for over-fitting.

---

## 17. Clustering and candidate discovery

**Purpose.** Group stocks by behaviour to (i) define sector-like blocks without relying on a classification scheme, (ii) restrict candidate relationships (for example pairs or baskets) to stocks that are statistically similar, (iii) diversify risk across clusters, and (iv) cross-check the factor structure.

**Evidence tag: [Common practice] / [Experimental]** for trading use. The correlation-based hierarchical-structure idea is due to Mantegna (1999), who built a hierarchical tree from the correlation matrix of stock returns and found that it gives an economic taxonomy; clustering is also used to reduce pair-search spaces (see [PAIRS_TRADING.md](PAIRS_TRADING.md), Section 22, and its references).

### 17.1 Inputs to clustering

- **Correlation-based distance** (Mantegna, 1999): $d_{ij}=\sqrt{2(1-\rho_{ij})}$. It is 0 for perfectly correlated stocks, $\sqrt2$ for uncorrelated, 2 for perfectly anti-correlated; it satisfies the triangle inequality.
- **PCA loadings** as coordinates: each stock is a point in factor space (loadings on the first few components); clusters are stocks with similar exposures.
- **Fundamental/descriptive features** (industry, size, valuation) either alone or combined.

### 17.2 How to use the clusters

Within a cluster, compare residuals (relative-value signals), test stationarity of spreads, and apply diversification limits per cluster. Clusters are a *screening tool*; the signal and risk model still need the rest of the pipeline.

### 17.3 Assumptions and weaknesses

- Cluster membership is unstable across windows and parameter choices; stocks near the boundary flip.
- A clustering algorithm always returns clusters, even from noise; the number of clusters is a choice.
- Correlation clusters reflect the dominant factor (the market): without removing it first, all stocks look similar.
- Clustering on the same sample that is then used for evaluation is data leakage.

---

## 18. K-means and hierarchical clustering

### 18.1 K-means **[Established]**

Choose $k$; find cluster centres $\mu_1,\dots,\mu_k$ and assignments minimising

$$
\sum_{j=1}^{k}\sum_{i\in S_j}\lVert x_i-\mu_j\rVert^{2}
$$

Algorithm (Lloyd): initialise centres; assign each point to the nearest centre; recompute each centre as the mean of its points; repeat until assignments stop changing.

**Worked example (toy).** Each stock is a point (loading on PC1, loading on PC2): A1 $(0.40,0.35)$, A2 $(0.42,0.30)$, A3 $(0.38,0.40)$, B1 $(0.41,-0.33)$, B2 $(0.39,-0.38)$, B3 $(0.43,-0.30)$. Start with centres at A1 and B1, $k=2$.

*Assignment.* Distances to centre 1 $(0.40,0.35)$ and centre 2 $(0.41,-0.33)$:

| Stock | to centre 1 | to centre 2 | cluster |
|---|---|---|---|
| A1 | 0.000 | 0.680 | 1 |
| A2 | 0.054 | 0.630 | 1 |
| A3 | 0.054 | 0.731 | 1 |
| B1 | 0.680 | 0.000 | 2 |
| B2 | 0.730 | 0.054 | 2 |
| B3 | 0.651 | 0.036 | 2 |

*Update.* New centres: cluster 1 mean $(0.400,0.350)$; cluster 2 mean $(0.410,-0.337)$. A second pass gives the same assignment: the algorithm has converged, recovering sectors A and B.

**Weaknesses:** needs $k$; depends on the initialisation (run many starts); finds roughly spherical clusters of similar size; sensitive to feature scaling and outliers; assignments are hard (a stock cannot belong to two clusters).

### 18.2 Hierarchical (agglomerative) clustering **[Established]**

Start with every stock as its own cluster; repeatedly merge the two closest clusters; the result is a tree (dendrogram); cut it at a chosen height to get clusters. The "closest" definition is the linkage: single (nearest members), complete (farthest), average (mean of all pairwise distances) or Ward (minimum increase in within-cluster variance; defined for Euclidean distances).

**Worked example (toy).** Four stocks with correlations $\rho_{AB}=0.8,\rho_{AC}=0.3,\rho_{AD}=0.2,\rho_{BC}=0.35,\rho_{BD}=0.25,\rho_{CD}=0.7$. Distances $d=\sqrt{2(1-\rho)}$:

| | A | B | C | D |
|---|---|---|---|---|
| A | 0 | 0.632 | 1.183 | 1.265 |
| B | 0.632 | 0 | 1.140 | 1.225 |
| C | 1.183 | 1.140 | 0 | 0.775 |
| D | 1.265 | 1.225 | 0.775 | 0 |

- Step 1: smallest distance is A-B (0.632): merge into $\{A,B\}$.
- Step 2: next smallest is C-D (0.775): merge into $\{C,D\}$.
- Step 3 (average linkage): distance between $\{A,B\}$ and $\{C,D\}$ is $(1.183+1.265+1.140+1.225)/4=1.203$: merge.

Cutting the tree below the last merge gives two clusters $\{A,B\},\{C,D\}$. The dendrogram height of the last merge (1.203) is large relative to the first two (0.632, 0.775), confirming two well-separated groups.

![Clustering](img/sa_07_clustering.png)

*Figure 7. Hypothetical / synthetic data (40 stocks, first 500 days). Left: average-linkage dendrogram on $d=\sqrt{2(1-\rho)}$; cutting into four clusters recovers the four simulated sectors exactly (adjusted Rand index = 1.00). Right: K-means ($k=4$) on loadings on the first five PCA components also recovers the sectors (adjusted Rand index = 1.00); the plot shows components 2 and 3, where sectors 2 and 3 overlap and are separated by other components. K-means on the first component alone fails (adjusted Rand index = −0.04), because PC1 is the market and carries no sector information.*

**What the example does and does not show.** The simulation has *clean* sector blocks (strong, equal-strength sector factors). Real sectors blur and clusters are less well-defined; recovery of known sectors in a simulation is an optimistic test.

**Weaknesses of hierarchical methods:** greedy (an early bad merge is never undone); linkage choice matters (single linkage chains; Ward assumes Euclidean geometry); cost grows with $N^2$ memory; the cut level is a choice. **Practical tip:** remove the first (market) component, or work with residual correlations, before clustering.

---

## 19. Portfolio construction and optimisation

### 19.1 Objective

Given an expected-return forecast $\alpha$ (residual signal), a covariance model $\Sigma$, current weights $w_0$ and costs, the classic mean-variance formulation (Markowitz, 1952) with practical terms is

$$
\max_{w}\;\;\alpha^{\top}w\;-\;\frac{\lambda}{2}\,w^{\top}\Sigma w\;-\;\kappa\,\lVert w-w_0\rVert_1
\quad\text{s.t.}\quad Cw=0,\;\;\lVert w\rVert_1\le G,\;\;|w_i|\le u_i
$$

- $\alpha^{\top}w$: expected return of the portfolio.
- $\tfrac{\lambda}{2}w^{\top}\Sigma w$: risk penalty; $\lambda$ is risk aversion.
- $\kappa\lVert w-w_0\rVert_1$: transaction-cost penalty proportional to trading $|w-w_0|$.
- $Cw=0$: neutrality constraints (Section 14).
- $\lVert w\rVert_1\le G$: gross leverage limit; $|w_i|\le u_i$: position caps (liquidity, risk).

Without constraints or costs the optimum is $w^{*}=\tfrac1\lambda\Sigma^{-1}\alpha$: it is proportional to $\Sigma^{-1}\alpha$, not to $\alpha$. With a factor covariance $\Sigma=B\Sigma_fB^{\top}+D$ the inverse is computed efficiently, and *the optimiser itself hedges factor exposures* because factor risk is penalised.

### 19.2 Approaches

| Approach | Description | Tag |
|---|---|---|
| **Signal-proportional weights + projection** | $w\propto$ signal, project onto $Cw=0$, scale to gross; solves the optimisation exactly when $\Sigma=I$ and no costs. Used in this document's simulation. | [Common practice] |
| **Constrained mean-variance** | The problem above with a factor risk model | [Established] (Markowitz, 1952) |
| **Cost-aware optimisation** | Includes the turnover penalty; can trade off alpha decay against cost | [Common practice] (see Isichenko, 2021, for a book-length treatment) |
| **Risk-parity-style allocation** | Equalise risk contributions (Section 21) | [Common practice] |
| **Hierarchical risk parity** | Allocate along a clustering tree; avoids inverting $\hat\Sigma$ (López de Prado, 2016) | [Experimental] |
| **Shrunk covariance / eigenvalue clipping** | Stabilise inputs (Section 5.3) | [Established] |

### 19.3 Trading toward the target

Trading all the way to a new target each day maximises tracking but also turnover. A partial-adjustment rule

$$
w_t=w_{t-1}+\eta\,(w^{\text{target}}_t-w_{t-1}),\qquad 0<\eta\le1
$$

trades a fraction $\eta$ of the gap. The simulation uses $\eta=0.3$. Smaller $\eta$ reduces cost and also slows capture of a fast-decaying signal: the right value depends on signal half-life and cost (a cost-aware optimiser makes this trade-off automatically).

### 19.4 Assumptions and weaknesses

- **Error maximisation.** Optimisers exploit errors in $\alpha$ and $\Sigma$: they overweight assets with spuriously high expected return or low estimated risk. Out-of-sample risk is higher than in-sample.
- **Instability.** Small input changes produce large weight changes (high turnover). Constraints and shrinkage reduce this.
- **Garbage in:** the optimiser cannot repair a poor signal.
- **Risk model error:** underestimated factor or tail risk makes the portfolio appear safer than it is.
- **Constraints are not free:** each binding constraint reduces expected return (Section 14.3).

---

## 20. Position sizing and risk allocation

### 20.1 From signal to size

| Method | Rule | Comment |
|---|---|---|
| **Signal-proportional** | $w_i\propto-s_i$ | Larger deviation, larger bet. Ignores that residual volatility differs by stock |
| **Inverse-volatility** | $w_i\propto-s_i/\hat\sigma_{\varepsilon,i}$ | Equalises the risk taken per unit of signal |
| **Forecast-over-variance** | $w_i\propto\alpha_i/\hat\sigma^2_{\varepsilon,i}$ | Optimal for uncorrelated assets in mean-variance terms; very sensitive to tiny volatility estimates |
| **Equal weight within long and short** | Rank, then equal | Robust, ignores signal strength |
| **Risk budgeting** | Allocate a risk budget per sector/cluster, then within it | Controls concentration |

**Example (inverse-volatility sizing).** Two stocks both have $s=2$. Stock X has residual volatility 1% per day, stock Y has 2%. Inverse-volatility sizes are proportional to $2/1=2$ and $2/2=1$: X gets 2/3 and Y gets 1/3 of the combined risk-equivalent position, so each contributes equal volatility.

### 20.2 Caps and risk allocation

- **Single-name cap:** $|w_i|\le u$ (for example 2-5% of capital); in the neutral toy of Section 14.3 two names hold 72% of gross, an extreme concentration that a cap would prevent.
- **Liquidity cap:** $|w_i|V\le p\cdot\mathrm{ADV}_i$ (Section 4.2).
- **Sector / cluster cap:** gross per sector or cluster limited.
- **Risk allocation:** budget the *risk contribution* (Section 21.1), not just dollars: equal-dollar positions can have wildly unequal risk.

### 20.3 Kelly-style sizing

Kelly sizing requires the true expected return and variance. Estimated edges are noisy and biased upward by selection, so full Kelly overbets. Treat it as theory; fractional sizing or volatility targeting is safer. **[Experimental]** in this application.

### 20.4 Assumptions and weaknesses

Sizing from estimated volatilities inherits estimation error: stocks with erroneously low volatility estimates receive too much risk. Dollar-neutral does not mean risk-neutral across names or sectors.

---

## 21. Volatility targeting and risk parity

### 21.1 Risk contributions

For weights $w$ and covariance $\Sigma$, portfolio volatility is $\sigma_p=\sqrt{w^{\top}\Sigma w}$. The contribution of asset $i$ is

$$
\mathrm{RC}_i=\frac{w_i(\Sigma w)_i}{\sigma_p},\qquad \sum_i\mathrm{RC}_i=\sigma_p
$$

- $(\Sigma w)_i$: covariance of asset $i$ with the portfolio; so $\mathrm{RC}_i$ is how much of the portfolio's volatility asset $i$ is responsible for (it can be negative for a hedge).

**Risk parity / equal risk contribution (ERC):** choose $w$ so that $\mathrm{RC}_i=\sigma_p/N$ for all $i$ (Maillard, Roncalli and Teïletche, 2010; they show an ERC portfolio's volatility lies between that of the minimum-variance and equal-weight portfolios).

**Worked example (toy).** Three assets with volatilities $(1\%,2\%,1.5\%)$ and correlations $\rho_{12}=0.3,\rho_{13}=0.2,\rho_{23}=0.4$.

| Allocation | Weights | Risk-contribution shares |
|---|---|---|
| Equal weight | (33.3, 33.3, 33.3)% | (16.6, 50.7, 32.8)% |
| Inverse volatility | (46.2, 23.1, 30.8)% | (31.3, 35.4, 33.3)% |
| ERC (iterative solution) | (47.7, 21.8, 30.5)% | (33.3, 33.3, 33.3)% |

Equal dollars gives 51% of the risk to the most volatile asset. Inverse-volatility is close to ERC when correlations are similar; ERC is exact. Portfolio volatility of ERC weights: 1.00% per day.

**For the neutral six-stock book of Section 14.3** (weights −13.5, +8.2, +5.4, +1.4, −36.5, +35.1%): daily portfolio volatility $=0.642\%$ ($10.2\%$ annualised, $\sqrt{252}$ scaling); risk shares $(6.4,1.6,1.4,0.05,54.5,36.1)\%$: **two names carry 90.5% of the risk**. The unneutralised raw book has volatility $0.623\%$ ($9.9\%$ annualised) with $23.0\%$ of its variance from factors; the neutral book has 0% factor variance (all risk is idiosyncratic). So **neutralising removes factor risk but, here, slightly raises total risk and concentrates it**; the benefit is that the remaining risk is the risk we are paid to take.

### 21.2 Volatility targeting

Scale the book so that expected volatility equals a target:

$$
k_t=\min\!\Bigl(k_{\max},\;\frac{\sigma^{\text{target}}}{\hat\sigma_{p,t}}\Bigr),\qquad w_t\leftarrow k_tw_t
$$

Example: realised volatility 8% annualised and a 10% target give $k=10/8=1.25$ (increase exposure by 25%); in a volatile period with realised 16%, $k=0.625$.

Moreira and Muir (2017) report that scaling factor-portfolio returns by the inverse of their recent realised variance raised Sharpe ratios in their sample (volatility-managed portfolios); their results are for a specific set of equity factor portfolios and should not be assumed to carry over to a stat-arb book (the exact rebalancing frequency and factor list were not re-verified here).

### 21.3 Assumptions and weaknesses

- **Forecast lag:** volatility estimated from the past underestimates a sudden spike, so leverage is highest just before losses in a regime change.
- **Leverage and financing limits** cap the scaling; targeting adds turnover (cost).
- **Risk parity** takes weights from $\hat\Sigma$, so errors in correlation feed directly into weights; it assumes the risk model is right.
- Neutral books can have *low* risk but still large tail losses when correlations jump.

---

## 22. Kalman filters and dynamic models

**Evidence tag:** Kalman filter **[Established]** (Kalman, 1960); use for dynamic betas in stat arb **[Common practice]**; evidence of out-of-sample benefit is mixed and must be tested. The state-space equations, the recursion and a numerical example for a *two-asset* hedge ratio are in [PAIRS_TRADING.md](PAIRS_TRADING.md), Section 21; this section only describes what changes for many stocks.

### 22.1 Time-varying factor loadings

For stock $i$, let the state be its loadings $\theta_{i,t}=(\beta_{i,t},\gamma_{i,t})^{\top}$ following a random walk $\theta_{i,t}=\theta_{i,t-1}+w_{i,t}$, and the observation $r_{i,t}=H_t\theta_{i,t}+v_{i,t}$ with $H_t=(m_t,\,g_{k(i),t})$. Each stock has its own small filter; the market and sector returns are shared inputs. The filter output replaces rolling OLS betas, and its innovation is the residual.

**One-step example (toy).** Prior $\hat\theta=(1.2,1.0)$, state covariance $P=0.01\,I$, state noise $Q=10^{-5}I$, observation variance $R=0.005^2$. Today $m=0.008$, $g=0.003$ (so $H=(0.008,0.003)$) and the stock returned $r=0.0128$.

1. Prediction of the return: $H\hat\theta=0.008\times1.2+0.003\times1.0=0.0126$.
2. Innovation: $e=0.0128-0.0126=0.0002$ (the residual is $0.02\%$).
3. $P_{t|t-1}=0.01\,I+10^{-5}I=0.01001\,I$; $S=HP_{t|t-1}H^{\top}+R=0.01001\,(0.008^2+0.003^2)+2.5\times10^{-5}=2.573\times10^{-5}$.
4. Gain $K=P_{t|t-1}H^{\top}/S=(3.112,\;1.167)$.
5. Update $\hat\theta=(1.2,1.0)+K\,e=(1.2006,\;1.0002)$.

The loadings barely move because the residual is small relative to the observation noise; a large residual (news) would move them more, which is a built-in weakness: *the filter can absorb a genuine stock-specific move into its betas*.

### 22.2 Other dynamic models

- **Local-level model of the cumulative residual:** the equilibrium $m_t$ itself drifts; reduces the "equilibrium shift" weakness of Section 15.4.
- **Dynamic factor models / time-varying PCA:** loadings and factor covariances evolve.
- **Exponentially weighted regression:** a simple approximation that avoids a full state-space model.

### 22.3 Assumptions and weaknesses

- Random-walk loadings and Gaussian noise are assumptions; real loadings jump (earnings, M&A).
- $Q$ and $R$ are tuned parameters: tuning them to backtest profit is over-fitting.
- $N$ separate filters multiply the number of hyperparameters unless shared.
- A filter that adapts quickly hides structural breaks inside beta changes instead of flagging them (see Section 24).

---

## 23. Machine-learning-assisted statistical arbitrage

**Evidence tag: [Experimental].** Results are from specific samples and are not guarantees; the point of this section is to say where ML plausibly helps, where it adds risk, and what to be sceptical of.

### 23.1 Where ML is used

| Use | Idea | Notes |
|---|---|---|
| **Factor and residual extraction** | Nonlinear or latent-factor models replace linear PCA | Guijarro-Ordóñez, Pelger and Zanotti (arXiv, 2021) build residual portfolios from conditional latent factors |
| **Return forecasting from many features** | Trees and neural networks on firm characteristics and past returns | Gu, Kelly and Xiu (2020) compare machine-learning methods for measuring asset risk premiums; their abstract reports that trees and neural networks perform best and that the leading signals are variations on momentum, liquidity and volatility |
| **Signal extraction from residual histories** | Sequence models (for example transformers) read a stock's recent residual path | Same Guijarro-Ordóñez et al. paper: a convolutional transformer extracts time-series signals, then a trading policy is optimised under constraints. Their abstract reports high out-of-sample Sharpe ratios on daily US equities; such figures reflect the authors' sample, assumptions on costs and implementation, and should not be assumed to transfer |
| **Candidate discovery** | Clustering, embeddings (Sections 17-18) | Reduces search space |
| **Regime classification** | Hidden Markov or classifier models (Section 24) | Must be validated out of sample |
| **Cost and impact modelling** | Predict spread, volume, market impact | Useful and less prone to alpha-style overfitting |

Isichenko (2021) is a practitioner book on quantitative portfolio management for statistical arbitrage, including machine-learning forecasting, cost-aware portfolio construction and overfitting.

### 23.2 Risks specific to ML

- **Overfitting and data snooping:** flexible models fit noise; with a weak signal-to-noise ratio the *true* edge is small and easily swamped.
- **Data leakage:** features or labels using future information; normalisation fit on the full sample; overlapping labels across train/test (Section 30).
- **Non-stationarity:** relationships learned in one regime may not hold in the next.
- **Interpretability:** hard to diagnose a failure; hard to distinguish skill from luck.
- **Cost realism:** models that trade frequently are most exposed to cost mis-specification.
- **Reproducibility:** many hyperparameters; seeds; versioned data.

### 23.3 Safeguards

Use ML to *propose* (candidates, features, regimes) and keep the classical pipeline (factor neutrality, risk limits, cost model) as the decision layer; compare against a simple baseline (for example the s-score of Section 15); validate out of sample with purged splits (Section 29); count trials (Section 30); stress-test costs.

---

## 24. Regime detection and changing market relationships

Factor loadings, correlations, residual half-lives and residual volatility all change with market conditions. In crises correlations tend to rise, liquidity thins, borrow becomes scarce and reversals can fail or invert; quantitative equity portfolios have experienced sudden, crowded unwinds (Khandani and Lo, 2011).

### 24.1 Indicators

| Indicator | What it measures | Tag |
|---|---|---|
| **Average pairwise correlation** | Market-wide co-movement | [Common practice] |
| **Share of variance in the first eigenvalue** ($\lambda_1/N$) | Dominance of the market factor; typically rises when stocks move as one | [Common practice] |
| **Rolling residual half-life or AR coefficient $b$** | Whether residuals still mean-revert | [Common practice] |
| **Residual volatility / dispersion** | Size of stock-specific moves | [Common practice] |
| **Realised vs expected P&L** (strategy health) | Whether the strategy's own behaviour has changed | [Common practice] |
| **Markov-switching models** | Hidden calm/stress states with different parameters (Hamilton, 1989) | [Established] model; use here [Experimental] |
| **Change-point / structural-break tests** | Dated shifts in regression relationships (Bai and Perron, 1998) | [Established] |
| **Crowding proxies** | Overlap or co-movement of known factor portfolios | [Experimental] |

### 24.2 Adaptive responses

| Observation | Response |
|---|---|
| First-eigenvalue share rising / correlations jumping | Cut gross leverage; tighten stops; recheck neutrality (betas change) |
| Residual half-life lengthening or reversal weakening | Reduce size; raise the entry threshold; pause new entries |
| Residual volatility spike | Reduce size (volatility targeting, Section 21.2) |
| Strategy P&L diverging from model | Halt; investigate |
| Borrow tightening | Exclude names; recompute neutrality |

### 24.3 Assumptions and weaknesses

Regimes are identified with a lag: the response often comes after the loss. More adaptive systems have more parameters and over-fit more easily; test adaptivity out of sample and after costs. A drawdown limit and position limits are blunt but robust protections.

---

## 25. Transaction costs, slippage and turnover

**The edge in residual reversal is small; costs are the same order of magnitude.** This is the most important quantitative fact in this document.

### 25.1 Cost components

| Component | Description |
|---|---|
| **Commission and fees** | Broker, exchange, regulatory |
| **Half-spread** | Crossing the bid/ask costs about half the quoted spread each way |
| **Market impact** | The price moves against you as you trade; grows with trade size relative to volume; usually nonlinear |
| **Timing slippage** | Signal at the close, fill at the next open or later |
| **Borrow and financing** | Section 26 |
| **Opportunity cost** | Trades not filled |

Almgren and Chriss (2000) give a framework that trades volatility risk against impact cost in execution; real impact is nonlinear and depends on liquidity, so a single basis-point number is a simplification.

### 25.2 Turnover and cost arithmetic

Define daily turnover $\tau_t=\sum_i|w_{i,t}-w_{i,t-1}|$ (fraction of capital traded). With all-in cost $c$ per dollar traded:

$$
\text{daily cost}=c\,\tau_t,\qquad \text{annual cost}\approx252\,c\,\bar\tau
$$

**Simulation example (seed 1, 1,129 trading days).** Average turnover is $\bar\tau=0.193$ (19.3% of capital traded each day), and $c=5$ bp: daily cost $=0.193\times5\text{ bp}=0.965$ bp, i.e. **2.43% per year**, versus a gross return of **2.09% per year**.

**Break-even cost:**

$$
c^{*}=\frac{\bar r_{\text{gross}}-\bar r_{\text{borrow}}}{\bar\tau}
$$

here $3.4$ bp per dollar traded. Any realistic all-in cost above that makes the net return negative. For many liquid US stocks half-spreads alone can be of the order of a few basis points, so a break-even of 3.4 bp leaves very little room.

![Cost sensitivity](img/sa_10_cost_sensitivity.png)

*Figure 8. Hypothetical / synthetic data (seed 1). Net annualised Sharpe ratio as a function of the assumed all-in trading cost (1% per year borrow fee included). 0 bp: Sharpe 0.56 (annual return +1.65%); 1 bp: 0.39 (+1.17%); 2 bp: 0.23 (+0.68%); 5 bp: −0.26 (−0.78%); 10 bp: −1.09 (−3.21%); 20 bp: −2.73 (−8.08%). A strategy with a positive gross edge turns negative after a few basis points.*

### 25.3 Reducing turnover

- Dead band: do not trade small signals ($|s|<0.75$ in the simulation).
- Partial adjustment toward the target (Section 19.3; $\eta=0.3$ in the simulation).
- Cost-aware optimisation: penalise $|w-w_0|$ directly.
- Trade only when the expected gain exceeds the cost ("no-trade zone").
- Use signals with slower decay, or horizon-matched holding periods.
- Execute passively or over time, at the cost of slippage from delay.

### 25.4 Capacity

Costs rise with size: market impact is superlinear in trade size, so the break-even cost *falls* as capital increases. Net performance is therefore capacity-limited; a small account faces mostly spread cost, a large one mostly impact.

### 25.5 Assumptions and weaknesses

A flat basis-point cost ignores that costs differ by stock (small, illiquid names are much costlier), by time (wider spreads in stress, exactly when residuals are largest) and by order size. Backtests that assume mid-price execution overstate profits.

---

## 26. Short-selling availability and borrow costs

A long/short portfolio needs roughly half its gross exposure short. **Shorts are not free and not always available.** The mechanics (locate and borrow, fees that vary by stock, rebates, recall risk, short-squeeze risk, Rule 201 restrictions, dividend payments on shorts, margin) are described in [PAIRS_TRADING.md](PAIRS_TRADING.md), Section 16, with sources: D'Avolio (2002) on the market for borrowing stock and the SEC's Rule 201 release (SEC, 2010). They apply here with an additional portfolio dimension.

### 26.1 What changes with many stocks

1. **Selection correlates with signal.** Stocks the model wants to short after a large positive residual are often the stocks in demand (high short interest, news), which are also the most expensive or unavailable to borrow. The shortable set is not a random subset.
2. **Neutrality breaks when shorts are unavailable.** If a name cannot be shorted, the neutral projection must be re-solved without it (or longs reduced), changing the whole portfolio. Impose availability as a constraint in construction (Section 19), not as a post-hoc filter.
3. **Borrow costs are heterogeneous.** Most large, liquid stocks are cheap to borrow; a minority are expensive or unavailable (D'Avolio, 2002). The average cost depends on the mix of names the signal picks.
4. **Recall and crowding risk** affect many positions at once.

### 26.2 Arithmetic

Borrow cost per day is $\text{fee}\times\text{short notional}/252$.

**Simulation example.** Average gross exposure is 0.879, so about 0.440 of capital is short. A uniform 1%/year fee gives $0.440\times1\%=0.44\%$ per year (0.17 bp per day, as in the simulation).

**Stress (illustrative).** Suppose 20% of the short notional is hard to borrow at 10% per year and 80% at 1%: average fee $=0.2\times10\%+0.8\times1\%=2.8\%$; cost $=0.440\times2.8\%=1.23\%$ per year: **more than half of the 2.09% gross edge**.

### 26.3 Modelling rules

Use per-stock, per-date borrow availability and fees from a broker or data vendor; exclude un-borrowable names at the signal date; stress-test with higher fees and forced buy-ins; account for dividends owed on shorts around ex-dates.

---

## 27. Portfolio risk and exposure constraints

### 27.1 Risk decomposition

Using the factor model, portfolio variance splits into factor and idiosyncratic parts:

$$
\sigma_p^2=\underbrace{(B^{\top}w)^{\top}\Sigma_f\,(B^{\top}w)}_{\text{factor risk}}+\underbrace{\sum_iw_i^{2}\sigma^{2}_{\varepsilon,i}}_{\text{idiosyncratic risk}}
$$

- $B^{\top}w$: the portfolio's exposure to each factor (a $K$-vector).

**Toy example (Section 14.3).** Raw (unneutralised) book, scaled to gross 1: factor exposures $B^{\top}w=(-0.276,\,-0.025,\,-0.190)$ to (market, sector A, sector B): factor risk is **23.0%** of variance; neutral book: exposures are zero and factor risk is 0%. (These are model-based figures: they are only as reliable as $B$ and $\Sigma_f$.)

### 27.2 Typical exposure constraints

| Constraint | Typical form |
|---|---|
| Gross leverage | $\sum|w_i|\le G$ |
| Net exposure | $|\sum w_i|\le\epsilon$ (often 0) |
| Market beta | $|\sum w_i\beta_i|\le\epsilon_\beta$ |
| Sector / cluster net and gross | per-sector limits |
| Factor / style exposure | $|(B^{\top}w)_k|\le\epsilon_k$ |
| Single-name weight | $|w_i|\le u$ |
| Liquidity | $|w_i|V\le p\cdot\mathrm{ADV}_i$ |
| Borrow | no shorts in un-borrowable names; cost limit |
| Turnover | $\tau_t\le\bar\tau$ |
| Risk | target volatility; maximum factor-risk share; drawdown stop |
| Concentration | maximum risk share per name (e.g. no name above 5% of risk) |

### 27.3 Monitoring exposures

Exposures drift with prices and betas even without trading. Recompute exposures daily from current betas and re-project when limits are breached. Realised exposures differ from model exposures because betas are estimated; monitor realised correlation to the market and to known style factors (Section 31).

### 27.4 Tail and liquidity risk

A neutral book is not immune: in a crowded unwind, residuals move together and correlations between *positions* jump (Khandani and Lo, 2011). Stress-test: widen spreads; halve liquidity; double borrow fees; shock factor volatilities; apply a market-wide residual-momentum scenario.

### 27.5 Assumptions and weaknesses

Model risk ($\hat B,\hat\Sigma_f,\hat D$) is the largest uncertainty. Constraints are only as good as the exposures measured; unmodelled factors escape them.

---

## 28. Backtesting methodology

General principles (point-in-time data, next-bar execution, full cost model, estimating everything in-sample only, trial counts, null benchmarks) are in [PAIRS_TRADING.md](PAIRS_TRADING.md), Sections 23-25. Additional requirements for a multi-stock book:

1. **Point-in-time universe and corporate-action-adjusted data, including delisted stocks** (Section 4.3).
2. **Factor model re-estimated on rolling windows using only past data**, with the same procedure live. A factor model or PCA fitted on the whole sample is look-ahead.
3. **Strict timing:** signal at the close of $t$ from data through $t$; trades executed afterwards; P&L earned from $t+1$.
4. **Neutrality enforced with *estimated* betas**, and realised exposures measured afterwards.
5. **Borrow availability and fee** per stock-day; dividends on shorts.
6. **Cost model by stock** (spread, impact, commissions), not a global constant.
7. **Capacity:** participation limits and the assumption that your trades do not move prices.
8. **P&L attribution** into factor P&L and residual P&L to verify that profit comes from the intended source.
9. **Trial accounting:** every window length, threshold, factor count, cluster count and universe variant tried.

### 28.1 Synthetic demonstration of mechanics

The figures below illustrate a full pipeline on one simulated universe. **They are not evidence that statistical arbitrage works.** The residual mean reversion is generated by construction (about 20% of residual variance), and the seed (1) was *not* selected: it is simply the first of 20 and it is close to the middle of the results.

Pipeline (details in Appendix A): rolling 120-day regression on market + own-sector; rolling 60-day OU fit on the cumulative residual; s-score; dead band 0.75; contrarian weights; projection onto market-beta and sector neutrality; gross scaled to 1; partial adjustment $\eta=0.3$; cost 5 bp per dollar traded; borrow 1% per year on the short notional.

![Equity curves](img/sa_08_equity_curve.png)

*Figure 9. Hypothetical / synthetic data (seed 1; 1,129 trading days, starting at 1.0). Gross neutralised (before costs), net neutralised, and net without neutralisation.*

![Drawdowns](img/sa_09_drawdown.png)

*Figure 10. Hypothetical / synthetic data. Drawdowns of the gross and net neutralised curves in Figure 9.*

| Seed 1 | Gross (neutral) | Net (neutral) | Net (no neutralisation) |
|---|---|---|---|
| Total return | +9.6% | −3.6% | −3.1% |
| Annualised return | +2.09% | −0.78% | −0.59% |
| Annualised volatility | 2.95% | 2.95% | 4.71% |
| Sharpe ratio | 0.71 | −0.26 | −0.12 |
| Maximum drawdown | −3.4% | −6.1% | −9.7% |
| Average turnover (fraction of capital per day) | 0.193 | | |
| Average gross exposure | 0.879 | | |

### 28.2 The same pipeline over 20 simulated universes (seeds 1-20)

| Statistic over 20 universes | Value |
|---|---|
| Gross Sharpe: mean (range) | 0.75 (−0.56 to 1.88); positive in 18 of 20 |
| Net Sharpe: mean (range) | −0.14 (−1.44 to 0.94); positive in 6 of 20 |
| Net total return over 1,129 days: mean (range) | −2.0% (−19.1% to +13.8%) |
| Mean maximum drawdown: neutralised net / unneutralised net | −8.7% / −12.3% |
| Mean annualised volatility: neutralised / unneutralised | 3.3% / 5.3% |
| Mean turnover | 0.196 per day |

**What it shows.** The edge is real by construction (18 of 20 gross Sharpe ratios are positive), yet after 5 bp costs and 1% borrow only 6 of 20 are positive. Outcomes for one universe vary widely, so **a single backtest, even with identical rules, says little**. Neutralisation reduced volatility and drawdown in this set-up; it did not create profit.

### 28.3 Common mistakes

Fitting PCA or betas on the full sample; trading at the close that generated the signal; mid-price fills; no borrow constraints; survivor-biased universe; one global cost number; reporting only gross results; tuning thresholds on the whole history.

---

## 29. Walk-forward and out-of-sample validation

Section 24 of [PAIRS_TRADING.md](PAIRS_TRADING.md) describes the general design (formation/trading windows, train/validation/test, purging and embargo, null benchmarks). Multi-stock specifics:

1. **Rolling re-estimation.** The factor model, betas, residual-model parameters and risk model are re-estimated each period on a trailing window and applied only to the next period. In the simulation the windows (120 and 60 days), dead band, filter and partial-adjustment rate were fixed *a priori*, not tuned.
2. **Choose hyperparameters on a validation window**, then freeze them for a held-out test period used once.
3. **Cross-sectional holdout.** Hold out *stocks* (or whole sectors) as well as time: a model that only works on the stocks it was tuned on is over-fit.
4. **Purging and embargo** when holding periods overlap (López de Prado, 2018).
5. **Multiple regimes.** The out-of-sample span should include calm and stressed markets and, if possible, a period when quant strategies were crowded or unwound.
6. **Stability checks.** Performance across sub-periods, sectors and parameter neighbours: a result that disappears when a window length changes by 10% is a fluke.
7. **Monte-Carlo of the pipeline** (as in Section 28.2) tests whether the *procedure* is robust to sampling, but only for the data-generating process you assumed; it does not validate the signal on real markets.

**Limits.** Walk-forward gives one historical path per universe; confidence intervals are wide; the out-of-sample period is only as independent as your discipline in not peeking.

---

## 30. Overfitting, survivorship bias, look-ahead bias and data leakage

The general table of biases is in [PAIRS_TRADING.md](PAIRS_TRADING.md), Section 25. In multi-stock stat arb these specific forms recur:

| Bias | Form in this strategy | Defence |
|---|---|---|
| **Overfitting / data snooping** | Choosing window lengths, dead band, clip level, factor count $k$, number of clusters, optimiser parameters and cost assumptions to fit history | Fix choices before testing; record every variant tried; holdout; penalise (deflated Sharpe, Bailey and López de Prado, 2014; Bailey et al., 2014) |
| **Multiple testing** | Hundreds of residual series, many signals: some pass any threshold by luck | Demand a higher hurdle (Harvey, Liu and Zhu, 2016: a t-ratio above about 3 for new factors); out-of-sample confirmation |
| **Look-ahead** | PCA, betas, cluster assignments or standardisation fitted on the whole sample; using the close to trade the same close; restated fundamentals; index membership known only later | Rolling estimates with data through $t$; execute after the signal; point-in-time data |
| **Survivorship** | Universe from today's constituents; delisted names missing | Point-in-time universe including delisted securities |
| **Data leakage** | Features or labels overlapping the test period; hyperparameters chosen on the test set | Purged splits; fit everything inside the training fold |
| **Selection of the reported run** | Reporting the best universe, parameter set or period | Report the distribution (as in Section 28.2) |
| **Cost optimism** | Mid-price fills, zero borrow | Realistic cost and borrow model |
| **Implicit factor bets** | Residual signal secretly loads on a style factor (small, illiquid, high-volatility stocks) | Measure factor exposures of the signal and of the P&L |

**Count the degrees of freedom of this pipeline.** The simulation alone has: regression window $W$, OU window $L$, mean-reversion filter limit, dead band, clip level, adjustment rate $\eta$, neutralisation set, gross target, cost, borrow, universe screens. Even a modest grid of 5 values each across 6 of them is $5^6=15{,}625$ configurations: the best of such a grid will look good on *any* data.

---

## 31. Performance measurement and risk analysis

### 31.1 Core metrics

Standard return and risk metrics (total return, CAGR, annualised volatility, Sharpe, Sortino, drawdown, maximum drawdown, Calmar, hit rate, profit factor) and the statistical caution about Sharpe ratio estimation error (Lo, 2002) are defined in [PAIRS_TRADING.md](PAIRS_TRADING.md), Section 26. For a multi-stock book add:

| Metric | Definition | Why |
|---|---|---|
| **Mean IC and IC stability** | Section 16.3 | Signal quality independent of sizing |
| **Turnover** | $\bar\tau$ (fraction of capital per day) | Drives costs |
| **Cost drag** | $252\,c\,\bar\tau$ plus borrow | Gross-to-net gap |
| **Break-even cost** | $c^{*}$ (Section 25.2) | Safety margin versus actual costs |
| **Gross / net / beta / sector exposure** (mean and maximum) | Section 27 | Verifies neutrality |
| **Factor-adjusted alpha** | Intercept of $r_{p,t}=\alpha+\sum_k b_kf_{k,t}+u_t$ and its t-statistic | Profit net of factor exposure |
| **Correlation to market and style factors** | Of daily P&L | Residual market dependence |
| **Concentration** | Maximum single-name and top-5 risk shares | Hidden concentration |
| **Capacity** | Capital at which cost/impact erodes the edge | Scalability |
| **Attribution** | Factor P&L vs residual P&L | Source of profit |

### 31.2 Worked example (synthetic, seed 1)

Net neutralised: annualised return $-0.78\%$; volatility $2.95\%$; Sharpe $-0.26$; maximum drawdown $-6.14\%$; Calmar $=-0.78/6.14=-0.13$. Gross: return $2.09\%$; maximum drawdown $3.36\%$; Calmar $=2.09/3.36=0.62$. Correlation of net daily P&L with the next-day market return: $-0.05$ (neutralised) and $+0.04$ (unneutralised): both near zero.

**Reading it.** The gross numbers suggest a respectable low-volatility strategy; the net numbers show it does not pay its costs. A report showing only gross results would be misleading.

### 31.3 Risk analysis checklist

- Performance by regime (calm, stress), year, sector, size and liquidity bucket.
- Gross-to-net bridge: commissions, spread, impact, borrow, financing.
- Exposure history: beta, sector, style, gross, net, concentration.
- P&L attribution: factors vs residual.
- Stress tests: wider spreads, halved liquidity, double borrow, factor-volatility shocks, crowding unwinds.
- Capacity analysis: results at several capital levels.
- Drawdown analysis: depth, duration, behaviour in market-wide stress.
- Parameter-stability analysis: results when each hyperparameter is perturbed.
- Uncertainty: confidence intervals for Sharpe, deflated Sharpe, trial counts.

---

## 32. Implementation checklist for future work

Use this when changing any Statistical Arbitrage logic in this repository. It restates the document as questions; it is not code.

1. **Universe:** point-in-time, liquid, shortable, no pending events; screens documented; delisted names included in history (Section 4).
2. **Covariance:** sample size versus $N$; random-matrix edge checked; shrinkage or factor structure used (Section 5).
3. **Factor model:** factors defined and orthogonalised; number of factors chosen by a documented rule; estimation window and refit frequency fixed (Sections 8-13).
4. **Residuals:** model for residual stated (z-score, s-score, other); mean-reversion filter; fat tails considered (Section 15).
5. **Neutrality:** which exposures are constrained; betas estimated how; residual exposure measured (Section 14).
6. **Signal:** form, dead band, clip, scaling; IC measured on residual returns (Section 16).
7. **Portfolio:** objective, constraints, risk model, turnover control (Sections 19-21).
8. **Sizing:** single-name, sector, liquidity and risk-contribution limits (Section 20).
9. **Costs:** per-stock spread, impact, commission, borrow by stock-day, dividends on shorts; break-even cost computed (Sections 25-26).
10. **Risk:** exposure monitoring, stress tests, regime indicators and responses (Sections 24, 27).
11. **Timing:** signal at $t$, trade after $t$; no future data in any estimate (Section 28).
12. **Validation:** walk-forward, cross-sectional holdout, purged splits, untouched final test (Section 29).
13. **Overfitting control:** parameters fixed before testing; trial count recorded; null baselines (Section 30).
14. **Reporting:** net-of-cost results, exposures, attribution, distribution over runs (Section 31).
15. **Labelling:** synthetic or hypothetical results always labelled as such.

---

## 33. Notation glossary

| Symbol | Meaning |
|---|---|
| $N,\;T,\;K,\;k$ | Number of stocks; number of observations; number of factors; number of retained components or clusters |
| $r_{i,t},\;r_t$ | Return of stock $i$ on day $t$; vector of returns |
| $z_t$ | Standardised return vector |
| $\hat\Sigma,\;\hat C$ | Sample covariance and correlation matrices |
| $q=N/T$ | Dimension ratio |
| $\lambda_{\pm}$ | Random-matrix edges $(1\pm\sqrt q)^2$ |
| $V,\;\Lambda,\;\lambda_j,\;v_j$ | Eigenvector matrix, eigenvalue matrix, eigenvalues, eigenvectors |
| $f_{k,t},\;F_t$ | Factor returns |
| $B,\;\beta_{ik}$ | Factor loadings |
| $\Sigma_f,\;D$ | Factor covariance; diagonal idiosyncratic covariance |
| $\varepsilon_{i,t}$ | Residual return |
| $X_{i,t}$ | Cumulative residual |
| $a,\,b,\,\sigma_\zeta,\,\kappa,\,m,\,\sigma_{\text{eq}},\,s$ | AR(1) parameters and derived OU quantities; s-score |
| $w,\;w^{\text{raw}},\;w^{\perp}$ | Portfolio weights (fraction of capital); raw; neutralised |
| $C$ | Constraint matrix ($Cw=0$ means neutral) |
| $\alpha$ | Expected residual return (signal) |
| $\lambda$ (risk aversion), $\kappa$ (cost penalty) | Optimisation parameters (context disambiguates from eigenvalue) |
| $\eta$ | Partial-adjustment rate |
| $\tau_t,\;\bar\tau$ | Turnover |
| $c,\;c^{*}$ | All-in cost per dollar traded; break-even cost |
| $\mathrm{RC}_i$ | Risk contribution of asset $i$ |
| $\sigma_p$ | Portfolio volatility |
| $\mathrm{IC},\;\mathrm{IR},\;\mathrm{BR}$ | Information coefficient, information ratio, breadth |
| $\mathrm{ADV}_i,\;p$ | Average daily dollar volume; participation cap |

---

## 34. References

*Verification status is in Appendix B. Where a link is to an indexing site (RePEc/EconPapers/IDEAS, NBER, SSRN, arXiv), it is the record returned by a web search confirming the bibliographic details.*

### Statistical arbitrage and residual strategies

1. Avellaneda, M. and Lee, J.-H. (2010). "Statistical arbitrage in the US equities market." *Quantitative Finance* 10(7), 761-782. <https://ideas.repec.org/a/taf/quantf/v10y2010i7p761-782.html>
2. Krauss, C. (2017). "Statistical arbitrage pairs trading strategies: Review and outlook." *Journal of Economic Surveys* 31(2), 513-545. <https://econpapers.repec.org/RePEc:bla:jecsur:v:31:y:2017:i:2:p:513-545>
3. Jegadeesh, N. (1990). "Evidence of Predictable Behavior of Security Returns." *Journal of Finance* 45(3), 881-898. <https://econpapers.repec.org/RePEc:bla:jfinan:v:45:y:1990:i:3:p:881-98>
4. Lehmann, B. N. (1990). "Fads, Martingales, and Market Efficiency." *Quarterly Journal of Economics* 105(1), 1-28. Working-paper version (NBER w2533): <https://www.nber.org/papers/w2533>
5. Khandani, A. E. and Lo, A. W. (2011). "What Happened to the Quants in August 2007? Evidence from Factors and Transactions Data." *Journal of Financial Markets* 14(1), 1-46. Working-paper version (NBER w14465): <https://www.nber.org/papers/w14465>

### Factor models, PCA and covariance estimation

6. Fama, E. F. and French, K. R. (1993). "Common risk factors in the returns on stocks and bonds." *Journal of Financial Economics* 33(1), 3-56. <https://econpapers.repec.org/RePEc:eee:jfinec:v:33:y:1993:i:1:p:3-56>
7. Connor, G. and Korajczyk, R. A. (1986). "Performance measurement with the arbitrage pricing theory: A new framework for analysis." *Journal of Financial Economics* 15(3), 373-394. <https://econpapers.repec.org/RePEc:eee:jfinec:v:15:y:1986:i:3:p:373-394>
8. Bai, J. and Ng, S. (2002). "Determining the Number of Factors in Approximate Factor Models." *Econometrica* 70(1), 191-221. <https://econpapers.repec.org/RePEc:ecm:emetrp:v:70:y:2002:i:1:p:191-221>
9. Hotelling, H. (1933). "Analysis of a complex of statistical variables into principal components." *Journal of Educational Psychology* 24, 417-441 and 498-520. DOI: <https://doi.org/10.1037/h0071325> (identified through search-result listings; link not opened).
10. Laloux, L., Cizeau, P., Bouchaud, J.-P. and Potters, M. (1999). "Noise Dressing of Financial Correlation Matrices." *Physical Review Letters* 83(7), 1467-1470. <https://arxiv.org/abs/cond-mat/9810255>
11. Bouchaud, J.-P. and Potters, M. (2009). "Financial Applications of Random Matrix Theory: a short review." arXiv:0910.1205. <https://arxiv.org/abs/0910.1205>
12. Ledoit, O. and Wolf, M. (2004). "A well-conditioned estimator for large-dimensional covariance matrices." *Journal of Multivariate Analysis* 88(2), 365-411. <https://econpapers.repec.org/RePEc:eee:jmvana:v:88:y:2004:i:2:p:365-411>

### Clustering

13. Mantegna, R. N. (1999). "Hierarchical structure in financial markets." *European Physical Journal B* 11, 193-197. Preprint: <https://arxiv.org/abs/cond-mat/9802256>
14. scikit-learn: `PCA`. <https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.PCA.html>
15. scikit-learn: `KMeans`. <https://scikit-learn.org/stable/modules/generated/sklearn.cluster.KMeans.html> (URL follows the pattern of the verified PCA page; not individually returned by search.)
16. SciPy: `scipy.cluster.hierarchy.linkage`. <https://docs.scipy.org/doc/scipy/reference/generated/scipy.cluster.hierarchy.linkage.html>

### Portfolio construction and risk

17. Markowitz, H. (1952). "Portfolio Selection." *Journal of Finance* 7(1), 77-91. <https://www.jstor.org/stable/2975974> (JSTOR identifier reported in search results; full text behind subscription.)
18. Maillard, S., Roncalli, T. and Teïletche, J. (2010). "The Properties of Equally Weighted Risk Contribution Portfolios." *Journal of Portfolio Management* 36(4), 60-70. <https://econbiz.de/Record/the-properties-of-equally-weighted-risk-contribution-portfolios-maillard-s%C3%A9bastien/10008445483>
19. Moreira, A. and Muir, T. (2017). "Volatility-Managed Portfolios." *Journal of Finance* 72(4), 1611-1644. Working-paper version (NBER w22208): <https://www.nber.org/papers/w22208>
20. López de Prado, M. (2016). "Building Diversified Portfolios that Outperform Out of Sample." *Journal of Portfolio Management* 42(4), 59-69. <https://papers.ssrn.com/abstract=2708678>

### Dynamic models and regimes

21. Kalman, R. E. (1960). "A New Approach to Linear Filtering and Prediction Problems." *Journal of Basic Engineering* 82(1), 35-45. <https://www.cs.unc.edu/~welch/kalman/kalmanPaper.html>
22. Hamilton, J. D. (1989). "A New Approach to the Economic Analysis of Nonstationary Time Series and the Business Cycle." *Econometrica* 57(2), 357-384. <https://ideas.repec.org/a/ecm/emetrp/v57y1989i2p357-84.html>
23. Bai, J. and Perron, P. (1998). "Estimating and Testing Linear Models with Multiple Structural Changes." *Econometrica* 66(1), 47-78. <https://ideas.repec.org/a/ecm/emetrp/v66y1998i1p47-78.html>

### Machine learning

24. Gu, S., Kelly, B. and Xiu, D. (2020). "Empirical Asset Pricing via Machine Learning." *Review of Financial Studies* 33(5), 2223-2273. Working-paper version (NBER w25398): <https://www.nber.org/papers/w25398>
25. Guijarro-Ordóñez, J., Pelger, M. and Zanotti, G. (2021). "Deep Learning Statistical Arbitrage." arXiv:2106.04028. <https://arxiv.org/abs/2106.04028> (preprint; not independently confirmed as published).

### Costs, short selling and regulation

26. Almgren, R. and Chriss, N. (2000/2001). "Optimal execution of portfolio transactions." *Journal of Risk* 3(2), 5-39. <https://ideas.repec.org/a/rsk/journ4/2161150.html>
27. D'Avolio, G. (2002). "The Market for Borrowing Stock." *Journal of Financial Economics* 66(2-3), 271-306. <https://ideas.repec.org/a/eee/jfinec/v66y2002i2-3p271-306.html>
28. U.S. Securities and Exchange Commission (2010). Amendments to Regulation SHO (Rule 201 alternative uptick rule), Release No. 34-61595. <https://www.sec.gov/rule-release/34-61595>

### Backtesting, overfitting and performance measurement

29. Bailey, D. H. and López de Prado, M. (2014). "The Deflated Sharpe Ratio: Correcting for Selection Bias, Backtest Overfitting and Non-Normality." *Journal of Portfolio Management* 40(5), 94-107. <https://papers.ssrn.com/abstract=2460551>
30. Bailey, D. H., Borwein, J. M., López de Prado, M. and Zhu, Q. J. (2014). "Pseudo-Mathematics and Financial Charlatanism: The Effects of Backtest Overfitting on Out-of-Sample Performance." *Notices of the American Mathematical Society* 61(5), 458-471. DOI: <https://doi.org/10.1090/noti1105>
31. Harvey, C. R., Liu, Y. and Zhu, H. (2016). "... and the Cross-Section of Expected Returns." *Review of Financial Studies* 29(1), 5-68. Working-paper version (NBER w20592): <https://www.nber.org/papers/w20592>
32. Lo, A. W. (2002). "The Statistics of Sharpe Ratios." *Financial Analysts Journal* 58(4), 36-52. <https://ideas.repec.org/a/taf/ufajxx/v58y2002i4p36-52.html>

### Textbooks (cited by publisher; no link unless noted)

33. Isichenko, M. (2021). *Quantitative Portfolio Management: The Art and Science of Statistical Arbitrage.* Wiley. (Catalogue record: <https://www.oreilly.com/library/view/-/9781119821328/>)
34. Grinold, R. C. and Kahn, R. N. (2000). *Active Portfolio Management*, 2nd ed. McGraw-Hill. (Fundamental law of active management: $\mathrm{IR}\approx\mathrm{IC}\sqrt{\mathrm{BR}}$.)
35. Jolliffe, I. T. (2002). *Principal Component Analysis*, 2nd ed. Springer.
36. Hastie, T., Tibshirani, R. and Friedman, J. (2009). *The Elements of Statistical Learning*, 2nd ed. Springer. (K-means and hierarchical clustering.)
37. Hamilton, J. D. (1994). *Time Series Analysis.* Princeton University Press.
38. López de Prado, M. (2018). *Advances in Financial Machine Learning.* Wiley. (Purged cross-validation; backtest overfitting.)
39. Pole, A. (2007). *Statistical Arbitrage: Algorithmic Trading Insights and Techniques.* Wiley.
40. Chan, E. P. (2013). *Algorithmic Trading: Winning Strategies and Their Rationale.* Wiley.

### Related repository document

41. [PAIRS_TRADING.md](PAIRS_TRADING.md): two-stock pairs, cointegration tests, hedge ratios, half-life, Kalman hedge ratios, general backtesting biases and performance metrics.

---

## Appendix A: how the synthetic examples were generated

All charts and synthetic numbers come from one seeded simulation (Python: `numpy`, `scipy`, `scikit-learn`, `matplotlib`). The generating script is **not** part of this repository (this task is documentation only); the parameters are given so the setup can be reproduced.

**Data-generating process.** $N=40$ stocks in $4$ sectors of $10$; $1{,}250$ trading days after a 200-day burn-in.

- Market factor: daily drift 0.0003, standard deviation 0.9%.
- Sector factors (four, independent of the market): standard deviation 0.6% each; each stock has loading 1 on its own sector.
- Style factor: standard deviation 0.4%; stock exposures drawn from $\mathcal N(0,1)$.
- Market betas: uniform on $[0.7,1.3]$.
- Residual return: white noise (standard deviation 0.8%) plus the daily change of a stationary AR(1) "residual price" $X$ with coefficient 0.95 and innovation standard deviation 0.4%. This makes the mean-reverting part about 20% of residual variance ($2\sigma^2/(1+\phi)=1.64\times10^{-5}$ versus white noise $6.4\times10^{-5}$).
- All shocks are Student-t with 5 degrees of freedom, scaled to unit variance (fat tails).

**Estimation and trading rules.** Rolling 120-day regression of each stock on (equal-weighted market, own-sector average minus market); rolling 60-day AR(1) fit to the cumulative residual; s-score; stocks with fitted $b\ge0.97$ get zero signal; dead band $|s|<0.75$; $s$ clipped at ±3; raw weight $-s$; projection onto market-beta and sector neutrality; gross scaled to 1; partial adjustment $\eta=0.3$; weights chosen at the close of $t$ earn the return of $t+1$. Costs: 5 bp per dollar traded; 1% per year borrow on the short notional.

**Diagnostics.** Correlation matrix, PCA, variance decomposition, residual distribution and clustering use the first 500 days (illustration only; the trading simulation itself uses only rolling estimates). Chart seed: 1. The "20 universes" table runs seeds 1-20 (all seeds, none dropped). An earlier tuning pass chose the residual signal strength so the illustration is informative (stronger settings produced unrealistically high Sharpe ratios; weaker settings were uniformly negative); the doc reports the final setting and the full seed range.

**Limitations.** Real markets differ: volatility clustering, jumps, time-varying correlations, regime shifts, non-synchronous prices, crowding, news-driven residuals, varied liquidity. The simulation has none of these beyond fat tails.

---

## Appendix B: verification notes and known limits of this document

**Reference checks.** Each journal-article citation was checked by a web search against an independent bibliographic index (RePEc/IDEAS/EconPapers, NBER, SSRN, arXiv or publisher) confirming authors, year, title, journal, volume and page range. Links given are the URLs those searches returned. Caveats:

- *DOI links* (refs 9, 30) could not be opened from the authoring environment (the DOI resolver is blocked by network policy); the DOIs were read from search-result listings. The Hotelling article has an additional continuation record in the search results (pages 498-520).
- *Markowitz (1952):* the JSTOR identifier was reported in search results; the JSTOR page itself was not opened, and the OCR-garbled full texts returned were not used.
- *Almgren and Chriss:* the journal lists the paper as *Journal of Risk* vol. 3, pp. 5-39 issue 3(2); the 2000/2001 dating differs between sources.
- *Guijarro-Ordóñez, Pelger and Zanotti:* verified as an arXiv preprint (2021, revised 2022); a search result pointed to a later journal record that I could not confirm, so it is cited as a preprint only.
- *scikit-learn `KMeans` page:* the URL follows the same pattern as the verified `PCA` page; not individually returned.
- *Books* (refs 33-40) are cited by author, title, publisher and year from general knowledge, except Isichenko (2021), whose catalogue records (publisher, year, topic) were returned by search. The fundamental-law formula is quoted from general knowledge of Grinold and Kahn (2000) and not link-checked.
- *Paper-content claims* are limited to abstracts and indexing records: Jegadeesh (short-horizon reversals); Lehmann (weekly reversals, profits surviving spread and plausible-cost adjustments in his sample, attribution to liquidity); Khandani and Lo (unwinding of quant long/short portfolios July-August 2007; their hypotheses are described as indirect); Fama and French (market, size, book-to-market factors); Laloux et al. (random-matrix fit to S&P 500 correlations; doubts about blind use); Bouchaud and Potters (review of RMT results incl. Marchenko-Pastur); Ledoit and Wolf (shrinkage towards the identity); Maillard et al. (ERC volatility between minimum-variance and equal-weight); Moreira and Muir (volatility-managed portfolios raise Sharpe ratios in their sample); Mantegna (hierarchical tree from correlations; economic taxonomy); Gu, Kelly and Xiu (trees and neural networks best; momentum, liquidity, volatility signals); Guijarro-Ordóñez et al. (residual portfolios from latent factors, convolutional transformer, high reported out-of-sample Sharpe); Bai and Ng (consistent factor-number criteria). Where only an abstract was read, no detail beyond it is claimed.
- *The "s-score" name and the OU-fit procedure* are attributed to Avellaneda and Lee (2010) from the paper's abstract (PCA and ETF-regression residual strategies) and general knowledge of the approach; the specific thresholds and implementation details used here are illustrative, not theirs.
- *Marchenko-Pastur edges and eigenvalue formulas* are standard results (stated in the reviews cited); not re-derived here beyond the toy computations.
- *Regulatory claim* (Rule 201) follows the SEC release and secondary summaries (see [PAIRS_TRADING.md](PAIRS_TRADING.md), Appendix B); check current rules.

**Numerical checks.** All toy-number arithmetic (PCA, regression, s-score, projection, risk contributions, risk parity, Kalman step, clustering) and all synthetic statistics were computed in code during authoring and cross-checked by hand where practicable (the 2×2 PCA, the s-score, the projection constraints, the cost arithmetic). Quoted synthetic statistics come from one seeded run and are reproducible only with the Appendix A settings.

**Known limits.**

- Synthetic data cannot represent real markets. **No claim is made about the profitability of statistical arbitrage on real data.**
- The simulation's signal strength is a design choice; other settings would give very different gross and net results.
- Rule parameters (dead band, windows, thresholds) are illustrative, not recommendations.
- Statistical tests and estimated parameters have low power on windows of 60-250 days.
- Costs, borrow, taxes, margin and regulation are jurisdiction-, broker- and time-specific; this document does not give legal or tax advice.
- Two-stock pairs methods are intentionally not repeated; see [PAIRS_TRADING.md](PAIRS_TRADING.md).
