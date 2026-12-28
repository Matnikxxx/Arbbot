"""Card 50 on Yahoo's daily cash indexes. Runs in GitHub Actions; prints results, no prices. [Experimental]"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "index-low-close" / "code"))
import daily as Y

D = {n: Y.yahoo(s) for n, s in (("US500", "^GSPC"), ("US100", "^NDX"), ("US30", "^DJI"))}
own = ["US100", "US500"]
old, new = (lambda x: x[x["sell"] < Y.SPLIT]), (lambda x: x[(x["sig"] >= pd.Timestamp("2011-09-15")) & (x["sell"] < "2026-11-14")])
Y.compare("US100+US500, 2011-2026 (known)", D, own, "50", Y.CARD50, new)
Y.compare("LOCKED TEST US100+US500 to 2010", D, own, "50", Y.CARD50, old)
P = old(pd.concat([Y.rules(D[n])["50"]() for n in own]))
for a, b in ((1900, 1992), (1993, 2000), (2001, 2010)):
    Y.line(f"  {a}-{b}", P[P["sell"].dt.year.between(a, b)])
for n in own:
    Y.line(f"  {n}", old(Y.rules(D[n])["50"]()))
Y.line("  cost x3", old(pd.concat([Y.rules(D[n])["50"](cost=6e-4) for n in own])))
Y.line("  stop 2 (the other version)", old(pd.concat([Y.rules(D[n])["50"](stop=2.0) for n in own])))
Y.compare("US30, all years", D, ["US30"], "50", Y.CARD50, lambda x: x[x["sell"] < "2026-11-14"])
