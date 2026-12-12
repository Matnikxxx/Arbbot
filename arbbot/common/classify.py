"""Evidence-based classification of one strategy's research result (no forced winner)."""
from __future__ import annotations

CLASSES = ["Promising", "Requires further research", "Unstable", "Insufficient data",
           "Not economically viable", "Rejected"]


def classify(train: dict, val: dict, test: dict, test_gross: dict, test_conservative: dict,
             dsr_test: float | None, stability: float | None, survivorship_biased: bool,
             min_test_days: int = 250, min_trades: int = 20) -> dict:
    s = lambda m: (m or {}).get("sharpe", 0.0) or 0.0  # noqa: E731
    reasons = []
    if (test or {}).get("days", 0) < min_test_days or (test or {}).get("trades", 0) < min_trades:
        reasons.append(f"test period has {test.get('days', 0)} days and {test.get('trades', 0)} trades "
                       f"(need >= {min_test_days} days and >= {min_trades} trades)")
        return {"classification": "Insufficient data", "reasons": reasons}
    if s(test_gross) <= 0 and s(test) <= 0:
        reasons.append(f"no edge out of sample even before costs (gross Sharpe {s(test_gross):.2f}, net {s(test):.2f})")
        return {"classification": "Rejected", "reasons": reasons}
    if s(test_gross) > 0 and s(test) <= 0:
        reasons.append(f"gross out-of-sample Sharpe {s(test_gross):.2f} turns to {s(test):.2f} after base costs")
        return {"classification": "Not economically viable", "reasons": reasons}
    if s(val) <= 0 and s(test) <= 0:
        reasons.append("validation and test both non-positive after costs")
        return {"classification": "Rejected", "reasons": reasons}
    if (s(train) > 0) != (s(test) > 0) or (s(val) > 0) != (s(test) > 0) or (stability is not None and stability <= 0):
        reasons.append(f"sign changes across phases (train {s(train):.2f}, validation {s(val):.2f}, test {s(test):.2f}) "
                       f"or unstable parameter neighbourhood (score {stability})")
        return {"classification": "Unstable", "reasons": reasons}
    strong = (s(test) >= 0.5 and s(test_conservative) > 0 and (dsr_test or 0) >= 0.9 and s(val) > 0
              and (test.get("max_drawdown", -1) > -0.20))
    if strong and not survivorship_biased:
        reasons.append(f"test net Sharpe {s(test):.2f}, conservative-cost Sharpe {s(test_conservative):.2f}, DSR {dsr_test:.2f}")
        return {"classification": "Promising", "reasons": reasons}
    if strong:
        reasons.append("meets the numeric bar for Promising, but the universe is survivorship-biased "
                       "(current constituents), so the result is not yet trustworthy")
    else:
        reasons.append(f"positive but weak or not robust: test net Sharpe {s(test):.2f}, conservative {s(test_conservative):.2f}, "
                       f"DSR {dsr_test if dsr_test is not None else float('nan'):.2f}")
    return {"classification": "Requires further research", "reasons": reasons}


def classify_development(train: dict, val: dict) -> dict:
    """Verdict for a development run that stopped before the test period (evaluate_test=false)."""
    s = lambda m: (m or {}).get("sharpe", 0.0) or 0.0  # noqa: E731
    msg = f"development run, test period not evaluated: train net Sharpe {s(train):.2f}, validation {s(val):.2f}"
    if s(val) <= 0:
        return {"classification": "Rejected", "reasons": [msg + "; validation is not positive after costs"]}
    return {"classification": "Requires further research",
            "reasons": [msg + "; a single test-period evaluation is needed before any conclusion"]}
