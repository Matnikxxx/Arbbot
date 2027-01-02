# Saved swing strategies [Experimental]

The user saved these four on 2027-01-02. They hold for days. Rules are in the cards and frozen in `arbbot/ict/forward_set.py`; the simulated forward test is in `forward/README.md`. No orders are placed.

Backtest on HistData, 2022-01-01 to 2026-11-13, net of assumed costs:

| | Card | Markets | Wins | Trades a year | Average hold | Longest hold |
|---|---|---|---|---|---|---|
| 1 | `37_INDEX_OVERSOLD_LIMIT` | US100, US500 | 73% | 29 | 2.2 days | 12 days |
| 2 | `39_LINKED_CROSSES_SNAPBACK` | AUDCAD, NZDCAD, EURGBP | 83% | 46 | 2.3 days | 14 days |
| 3 | `40_US100_STRONG_DAY` | US100 | 76% | 28 | 3.2 days | 19 days |
| 4 | `50_INDEX_LOW_CLOSE_70` | US100, US500 | 76% | 32 | 1.8 days | 15 days |

Strategies 1 and 4 overlap. All four did much worse on older prices (see the cards). The Pine script of strategy 1 is `pine/strategy1_index_dips.pine`.
