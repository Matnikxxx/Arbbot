"""Card 46 on Yahoo's daily cash indexes. Runs in GitHub Actions; prints results, no prices. [Experimental]"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "index-low-close" / "code"))
import daily as Y

US = {"US500": "^GSPC", "US100": "^NDX", "US30": "^DJI"}
WORLD = {"Russell 2000": "^RUT", "DAX": "^GDAXI", "FTSE 100": "^FTSE", "CAC 40": "^FCHI", "Nikkei": "^N225", "Hang Seng": "^HSI", "ASX 200": "^AXJO", "TSX": "^GSPTSE"}
old, new = (lambda x: x[x["sell"] < Y.SPLIT]), (lambda x: x[(x["sig"] >= pd.Timestamp("2011-09-15")) & (x["sell"] < "2026-11-14")])
every = lambda x: x[x["sell"] < "2026-11-14"]
D = {}
for n, s in {**US, **WORLD}.items():
    try:
        D[n] = Y.yahoo(s)
        print(n, len(D[n]), "days from", D[n].index[0].date())
    except Exception as e:
        print(n, "not usable:", type(e).__name__, str(e)[:80])
own, w = ["US100", "US500"], [n for n in WORLD if n in D]
print()
Y.compare("US100+US500, 2011-2026 (known)", D, own, "46", Y.CARD46, new)
Y.compare("LOCKED TEST US100+US500 to 2010", D, own, "46", Y.CARD46, old)
P = old(pd.concat([Y.rules(D[n])["46"]() for n in own]))
for a, b in ((1900, 1992), (1993, 2000), (2001, 2010)):
    Y.line(f"  {a}-{b}", P[P["sell"].dt.year.between(a, b)])
Y.line("  US100", old(Y.rules(D["US100"])["46"]()))
Y.line("  US500", old(Y.rules(D["US500"])["46"]()))
Y.compare("US30, all years", D, ["US30"], "46", Y.CARD46, every)
Y.compare("other indexes, all years", D, w, "46", Y.CARD46, every)
for n in w:
    Y.line(f"  {n}", every(Y.rules(D[n])["46"]()))
Y.compare("other indexes, 2011-2026", D, w, "46", Y.CARD46, new)
