"""Shared simulated-execution and portfolio accounting.

Strategy-neutral: it knows symbols, shares, prices and costs, never signals. Each strategy engine
owns its own Ledger instance.

Conventions (disclosed in every report):
- Prices are the cache's adjusted series (default adjust=all). Shares are "adjusted shares" and
  may be fractional. Dividends are inside the adjusted returns: a short leg therefore pays
  dividends through its price path, so no separate dividend cash flow is added (no double count).
- Short proceeds are credited to cash; no rebate interest is earned and no interest is charged on
  cash (conservative simplification). Borrow fees accrue daily on short market value.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

from arbbot.common.config import CostScenario


@dataclass
class Fill:
    date: object
    symbol: str
    shares: float
    price: float
    notional: float
    cost: float
    tag: str = ""


@dataclass
class Ledger:
    initial_capital: float
    costs: CostScenario
    max_participation: float = 0.05
    cash: float = field(init=False)
    pos: dict = field(default_factory=dict)
    avg_cost: dict = field(default_factory=dict)
    realised: float = 0.0
    trading_costs: float = 0.0
    borrow_costs: float = 0.0
    traded_notional: float = 0.0
    fills: list = field(default_factory=list)
    rejected: list = field(default_factory=list)

    def __post_init__(self):
        self.cash = float(self.initial_capital)

    # --- costs -----------------------------------------------------------
    def cost_of(self, notional: float, shares: float, adv_dollars: float | None) -> float:
        n = abs(notional)
        bps = self.costs.half_spread_bps + self.costs.slippage_bps
        if adv_dollars and adv_dollars > 0:
            bps += self.costs.impact_bps_at_1pct_adv * math.sqrt((n / adv_dollars) / 0.01)
        return n * bps / 1e4 + abs(shares) * self.costs.commission_per_share

    def borrow_bps(self, sym: str) -> float:
        return self.costs.hard_to_borrow.get(sym, self.costs.borrow_bps_annual)

    # --- trading -----------------------------------------------------------
    def trade(self, date, sym: str, shares: float, price: float, adv_dollars: float | None = None, tag: str = ""):
        """Execute `shares` (signed) at `price`. Returns the Fill, or None if rejected."""
        if not shares or not math.isfinite(price) or price <= 0:
            return None
        old = self.pos.get(sym, 0.0)
        new = old + shares
        if new < -1e-12 and sym in self.costs.not_shortable and shares < 0:
            self.rejected.append((date, sym, shares, "not shortable"))
            return None
        if adv_dollars is not None:
            cap = self.max_participation * adv_dollars
            if cap <= 0:
                self.rejected.append((date, sym, shares, "no liquidity"))
                return None
            if abs(shares) * price > cap:
                shares = math.copysign(cap / price, shares)
                new = old + shares
        notional = shares * price
        cost = self.cost_of(notional, shares, adv_dollars)
        # Realised P&L on the part of the trade that reduces an existing position.
        if old and (old > 0) != (shares > 0):
            closed = min(abs(shares), abs(old)) * math.copysign(1, old)
            self.realised += closed * (price - self.avg_cost[sym])
        if abs(new) < 1e-9:
            self.pos.pop(sym, None)
            self.avg_cost.pop(sym, None)
        else:
            if old == 0 or (old > 0) != (new > 0):
                self.avg_cost[sym] = price  # opened or flipped: new basis
            elif abs(new) > abs(old):
                self.avg_cost[sym] = (self.avg_cost[sym] * old + price * shares) / new
            self.pos[sym] = new
        self.cash -= notional + cost
        self.trading_costs += cost
        self.traded_notional += abs(notional)
        f = Fill(date, sym, shares, price, notional, cost, tag)
        self.fills.append(f)
        return f

    def accrue_borrow(self, prices: dict, days: float = 1.0) -> float:
        fee = sum(-q * prices[s] * self.borrow_bps(s) / 1e4 * days / 252
                  for s, q in self.pos.items() if q < 0 and s in prices)
        self.cash -= fee
        self.borrow_costs += fee
        return fee

    # --- valuation -----------------------------------------------------------
    def market_value(self, prices: dict) -> float:
        return sum(q * prices[s] for s, q in self.pos.items())

    def equity(self, prices: dict) -> float:
        return self.cash + self.market_value(prices)

    def unrealised(self, prices: dict) -> float:
        return sum(q * (prices[s] - self.avg_cost[s]) for s, q in self.pos.items())

    def gross(self, prices: dict) -> float:
        return sum(abs(q) * prices[s] for s, q in self.pos.items())

    def net(self, prices: dict) -> float:
        return self.market_value(prices)

    def reconcile(self, prices: dict, tol: float = 1e-6) -> float:
        """Equity must equal capital + realised + unrealised - costs - borrow. Returns the error."""
        lhs = self.equity(prices)
        rhs = self.initial_capital + self.realised + self.unrealised(prices) - self.trading_costs - self.borrow_costs
        err = lhs - rhs
        if abs(err) > tol * max(1.0, self.initial_capital):
            raise AssertionError(f"ledger does not reconcile: equity {lhs:.6f} vs components {rhs:.6f}")
        return err
