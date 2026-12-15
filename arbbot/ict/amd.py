"""AMD session-sequence hypothesis test (research/ICT/10_AMD, M4). [Experimental]

For each NY trading date d:
- accumulation range [L_A, H_A] = low/high of bars in the Asia window (offsets from NY midnight of d);
- manipulation: in the London window, the first break of one side; if price closes back inside the
  range within `close_back_min` minutes and the other side was not broken first, the day is a
  'bull' (low broken) or 'bear' (high broken) manipulation day; a break with no close-back is a
  'breakout_down'/'breakout_up' day;
- outcome: delta = close of the last bar before dist_end minus open of the first bar at or after
  dist_start (default 08:30 -> 16:00 NY).

H0: P(delta > 0 | bull) = P(delta > 0) and P(delta < 0 | bear) = P(delta < 0), with the base rate
from all valid days in the same period. A descriptive frequency test, not a trading result.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd
from scipy import stats

from arbbot.ict import detect


@dataclass(frozen=True)
class AMDParams:
    asia_min: tuple[int, int] = (-240, 0)   # 20:00 previous day -> 00:00 NY
    manip_min: tuple[int, int] = (120, 300)  # 02:00 -> 05:00 NY (R2)
    dist_min: tuple[int, int] = (510, 960)   # 08:30 -> 16:00 NY (R2)
    close_back_min: int = 60                 # R2 example: N = 12 bars on 5m
    min_asia_bars: int = 120


def classify_days(df: pd.DataFrame, p: AMDParams) -> pd.DataFrame:
    idx = df.index
    H, L, O, C, S = (df[k].to_numpy() for k in ("high", "low", "open", "close", "spread"))
    ny_dates = pd.Index(detect.ny_index(df).date).unique()
    rows = []
    for d in ny_dates:
        if pd.Timestamp(d).weekday() >= 5:
            continue
        mid = pd.Timestamp(d).tz_localize(detect.NY)

        def span(a, b):
            lo = idx.searchsorted(mid + pd.Timedelta(minutes=a))
            hi = idx.searchsorted(mid + pd.Timedelta(minutes=b))
            return lo, hi

        a0, a1 = span(*p.asia_min)
        m0, m1 = span(*p.manip_min)
        d0, d1 = span(*p.dist_min)
        if a1 - a0 < p.min_asia_bars or m1 - m0 < 60 or d1 - d0 < 60:
            continue
        la, ha = L[a0:a1].min(), H[a0:a1].max()
        kind = "none"
        for t in range(m0, m1):
            dn, up = L[t] < la, H[t] > ha
            if dn and up:
                kind = "ambiguous"
                break
            if dn or up:
                end = idx.searchsorted(idx[t] + pd.Timedelta(minutes=p.close_back_min), side="right")
                kind = "breakout_down" if dn else "breakout_up"
                for s in range(t, min(end, m1)):
                    if (dn and H[s] > ha) or (up and L[s] < la):
                        kind = "ambiguous"
                        break
                    if (dn and C[s] > la) or (up and C[s] < ha):
                        kind = "bull" if dn else "bear"
                        break
                break
        delta = C[d1 - 1] - O[d0]
        rows.append({"date": d, "kind": kind, "asia_low": la, "asia_high": ha,
                     "open_dist": O[d0], "close_dist": C[d1 - 1], "delta": delta,
                     "ret_bps": 1e4 * delta / O[d0],
                     "spread_bps": 1e4 * np.nanmean([S[d0], S[d1 - 1]]) / O[d0]})
    return pd.DataFrame(rows)


def test(days: pd.DataFrame) -> dict:
    """Hit rates against the base rate of the same sample; binomial tests per side; combined z."""
    if days.empty:
        return {"n_days": 0}
    p_up = float((days["delta"] > 0).mean())
    out = {"n_days": len(days), "p_up_all_days": p_up,
           "counts": days["kind"].value_counts().to_dict()}
    z_num, z_var = 0.0, 0.0
    for kind, sign, p0 in (("bull", 1, p_up), ("bear", -1, 1 - p_up)):
        sub = days[days["kind"] == kind]
        n = len(sub)
        hits = int((np.sign(sub["delta"]) == sign).sum())
        signed = sign * sub["ret_bps"]
        net = signed - sub["spread_bps"]
        out[kind] = {
            "n": n, "hits": hits, "hit_rate": hits / n if n else float("nan"), "base_rate": p0,
            "binom_p_two_sided": float(stats.binomtest(hits, n, p0).pvalue) if n else float("nan"),
            "mean_signed_bps_gross": float(signed.mean()) if n else float("nan"),
            "mean_signed_bps_net": float(net.mean()) if n else float("nan"),
            "t_net": float(stats.ttest_1samp(net, 0).statistic) if n > 2 else float("nan"),
        }
        z_num += hits - n * p0
        z_var += n * p0 * (1 - p0)
    out["combined_z"] = z_num / np.sqrt(z_var) if z_var > 0 else float("nan")
    out["combined_p_two_sided"] = float(2 * stats.norm.sf(abs(out["combined_z"])))
    return out
