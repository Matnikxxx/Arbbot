# Market and instrument research

## Status of the facts in this file

- **Verified.** The NQ contract specification was seen via a search summary of CME's page and broker pages (E7).
- **Not verified in this session.** Every other contract detail is general market knowledge (exchange sessions, contract multipliers, how CFDs work). Check each against the venue's current specification page before use.
- **Not given at all.** No spread, slippage or volume figure is given as a number, because none was measured. Those must come from data.

## 1. Instruments requested

| Instrument | Common venues | Exchange-traded? | Trading hours (approx.) | Session relevance for ICT windows | Main cost drivers |
|---|---|---|---|---|---|
| XAUUSD (gold) | Spot OTC through FX/CFD brokers; COMEX gold futures (GC, MGC) | Futures yes; spot no | Nearly 24h on weekdays, with a daily break | London and NY sessions both active | Broker spread (widens at rollover and news); futures tick plus commission |
| EURUSD | Spot OTC; CME 6E futures | Futures yes | 24h Sunday evening to Friday afternoon NY | ICT's FX killzones were described for FX; London and London-NY overlap are the most active | Spread (varies by broker and time); commission on ECN accounts |
| GBPUSD | Spot OTC; CME 6B | Futures yes | As EURUSD | As EURUSD | As EURUSD |
| USDJPY | Spot OTC; CME 6J (quoted inverted, JPY/USD) | Futures yes | As EURUSD | Asia session also active | As EURUSD |
| NAS100 | CFD on the Nasdaq-100; CME NQ / MNQ futures | Futures yes; CFD no | CME Globex Sunday-Friday with a daily break (E7) | Cash index opens 09:30 NY; ICT NY AM and Silver Bullet windows are defined around it | Futures: tick 0.25 = $5 (NQ), $0.50 (MNQ) (E7) plus commission. CFD: broker spread and financing. |
| US30 | CFD on the Dow; CBOT YM / MYM | Futures yes | As NQ | As NQ | As NQ |
| US500 | CFD on the S&P 500; CME ES / MES | Futures yes | As NQ | As NQ | As NQ |
| BTCUSD | Spot and perpetual swaps on crypto exchanges; CME BTC/MBT futures | CME futures yes; spot and perpetuals are exchange-traded but unregulated in many places | Spot 24/7; CME has a weekly break | ICT sessions are defined in NY time and have no exchange-session basis in 24/7 markets | Taker/maker fees, funding (perpetuals), spread. R6: costs decided the result. |
| ETHUSD | As BTC | As BTC | As BTC | As BTC | As BTC |

## 2. Forex versus futures

| Aspect | Spot FX / CFD | Exchange futures |
|---|---|---|
| Price source | Each broker's own quote stream, so highs and lows differ between brokers | One central order book; one official high and low |
| Effect on "liquidity sweeps" | A sweep of a level on one broker's feed may not occur on another's. Pools are feed-dependent. | Sweeps are defined on the exchange's prints |
| Volume | Tick count only (broker-specific); no consolidated volume | True traded volume |
| Costs | Variable spread; may widen around 17:00 NY rollover and news | Fixed tick size; commission plus exchange fees; slippage |
| Contract roll | None, but daily swap/financing | Quarterly roll. A continuous series needs a stated roll method, and back-adjustment changes historical levels. |
| Data | Free broker histories vary in quality. Dukascopy publishes historical FX/CFD ticks (`datafeed.dukascopy.com` is reachable from this environment). It is one broker's feed; check its licence before use. | Paid vendors (Databento used by R2 and R5; IBKR used by R5). Licensing restricts redistribution. |

**Implication for ICT research.** Pools such as PDH/PDL, session highs and equal highs depend on exactly which prints are in the data. For FX the result depends on the feed. Futures give a single objective tape, which is why most coded ICT research found here used index futures (R1, R2, R5).

## 3. CFDs versus exchange futures for indices

- **CFDs** (NAS100, US30, US500): the broker sets the price around the underlying or future, plus its own spread and overnight financing. Behaviour around the cash open and outside cash hours depends on the broker's pricing model.
- **Futures** (NQ/ES/YM and their micro contracts): the price is the exchange price. Costs are explicit. The trading day runs 18:00-17:00 NY, so the definition of the "previous day" for PDH/PDL must be stated: Globex day or cash 09:30-16:00.

## 4. Session, volatility, spread and liquidity

- **Intraday volatility cycles.** Regular, strong intraday volatility patterns in FX and equities are well documented (E3). That supports the idea that the time of day matters for *volatility and range*. It does not show that ICT windows predict *direction*.
- **Stop clustering.** In FX, stop orders cluster just beyond round numbers, and crossing those levels accelerates moves (E1, E2). That is consistent with the "liquidity" narrative but is not a test of it.
- **Spread.** Expect wider spreads in thin hours: Asia for EUR and GBP crosses, the FX daily rollover, crypto weekends. Measure spread by time bucket from quote data; do not assume it.
- **News.** 08:30 NY US data releases fall inside the NY AM killzone. Slippage on stop orders around releases must be modelled, or the release minutes excluded.

## 5. Data needed for a future ICT backtest phase

| Need | Why |
|---|---|
| 1-minute OHLCV (minimum) for every instrument, with a time zone | ICT entries are defined on 1-5m bars; sessions are defined in NY time |
| Tick or top-of-book quotes for at least a sample period | Spread by time of day; intrabar ordering of stop versus target |
| A documented futures roll method (ratio or difference back-adjustment, or unadjusted per-contract data) | Session and PDH/PDL levels must be on the contract actually traded |
| Economic calendar timestamps | News filter; slippage modelling |
| Exchange holiday and early-close calendar | Session windows on shortened days |
| Venue fee schedules | Commission and exchange fees per contract or per notional |

Licensing must be checked before any vendor data is committed. Arbbot's `data/` directory is git-ignored.
