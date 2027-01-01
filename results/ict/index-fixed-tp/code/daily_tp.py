"""Card 37's signal with a fixed target and no day limit (60 days here) on Yahoo's daily cash indexes. Prints results, no prices. [Experimental]"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "index-low-close" / "code"))
import daily as Y

D = {n: Y.yahoo(s) for n, s in (("US500", "^GSPC"), ("US100", "^NDX"))}
old, new = (lambda x: x[x["sell"] < Y.SPLIT]), (lambda x: x[(x["sig"] >= pd.Timestamp("2011-09-15")) & (x["sell"] < "2026-11-14")])
for tp in (0.75, 1.0, 2.0):
    base = {**Y.CARD37, "target": tp, "exit_": None, "days": 60}
    Y.CARD37 = base                                                     # rules() reads it when called
    Y.compare(f"TP {tp}, 2011-2026 (known)", D, list(D), "37", base, new)
    Y.compare(f"TP {tp}, before 2010-11-14", D, list(D), "37", base, old)
