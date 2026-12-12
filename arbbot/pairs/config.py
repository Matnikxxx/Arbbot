"""Pairs Trading parameters. Defaults follow the illustrative rules in PAIRS_TRADING.md Sections 7-13."""
from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field, model_validator


class PairsParams(BaseModel):
    # Formation / trading windows (walk-forward, Section 24.1). Trading days, not calendar days.
    formation_days: int = Field(252, ge=60, le=756)
    trading_days: int = Field(126, ge=21, le=504)
    # Candidate funnel (Section 7.1): economic prior, cheap pre-filter, cointegration, tradability.
    group_by: Literal["industry", "sector"] = "industry"
    min_return_corr: float = Field(0.5, ge=-1, le=1, description="Cheap pre-filter only, never proof (Section 2)")
    coint_pvalue: float = Field(0.05, gt=0, lt=1)
    fdr: Literal["bh", "none"] = "bh"
    fdr_q: float = Field(0.10, gt=0, lt=1)
    half_life_min: float = Field(2.0, ge=0.5)
    half_life_max: float = Field(40.0, ge=1)
    max_beta_instability: float = Field(0.5, gt=0, description="|beta_1st_half - beta_2nd_half| / |beta|")
    tradability_move_z: float = Field(1.5, gt=0, description="Reference spread move (in formation sd) for the cost filter, Section 17.2")
    min_edge_cost_ratio: float = Field(2.0, ge=0, description="Reference spread move per $ gross / round-trip cost per $ gross")
    max_pairs: int = Field(20, ge=1, le=200)
    max_pairs_per_stock: int = Field(2, ge=1, le=20)
    # Hedge ratio and spread (Sections 9-10, 21). Log-price spread: s = ln y - a - b ln x.
    hedge: Literal["ols", "rolling", "kalman"] = "ols"
    rolling_window: int = Field(120, ge=30, le=504)
    kalman_delta: float = Field(1e-4, gt=0, lt=1)
    # Signal rules (Sections 11-12).
    zscore_window: int = Field(60, ge=10, le=504)
    entry_z: float = Field(2.0, gt=0)
    exit_z: float = Field(0.5, ge=0)
    stop_z: float = Field(4.0, gt=0)
    max_hold_halflives: float = Field(3.0, gt=0, description="Time stop in multiples of the formation half-life")
    breakdown_check_days: int = Field(21, ge=1)
    breakdown_window: int = Field(126, ge=30)
    breakdown_pvalue: float = Field(0.20, gt=0, le=1, description="Rolling ADF p above this closes and blocks the pair")
    vol_filter_mult: float = Field(2.0, gt=0, description="No entry if current spread vol > mult x formation vol")
    regime_filter: bool = Field(False, description="No new entries in the 'stressed' volatility regime")
    # Sizing (Section 14).
    pair_gross_alloc: float = Field(0.10, gt=0, le=1, description="Gross notional per pair as fraction of equity")
    max_gross_leverage: float = Field(2.0, gt=0)
    max_participation: float = Field(0.05, gt=0, le=1)

    @model_validator(mode="after")
    def _rules(self):
        if not (self.exit_z < self.entry_z < self.stop_z):
            raise ValueError("need exit_z < entry_z < stop_z")
        if self.half_life_min >= self.half_life_max:
            raise ValueError("half_life_min must be below half_life_max")
        return self


class PairsConfig(BaseModel):
    params: PairsParams = PairsParams()
    search: dict[str, list] = Field(default_factory=lambda: {
        "entry_z": [1.5, 2.0, 2.5], "exit_z": [0.0, 0.5], "zscore_window": [40, 60],
        "formation_days": [252], "hedge": ["ols"]})
    search_mode: Literal["grid", "random"] = "grid"
    experimental: dict[str, list] = Field(default_factory=lambda: {"hedge": ["kalman"]},
                                          description="Variants run alongside the selected baseline and reported separately")
