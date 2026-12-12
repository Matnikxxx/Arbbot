"""Statistical arbitrage parameters. Defaults follow STATISTICAL_ARBITRAGE.md Sections 8-21 and the
illustrative pipeline of Section 28.1 (not recommendations)."""
from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field, model_validator


class StatArbParams(BaseModel):
    model: Literal["pca", "sector"] = Field("pca", description="pca: statistical factors; sector: market + own-sector regression")
    estimation_window: int = Field(252, ge=60, le=1000, description="Trading days used to fit factors and betas")
    factor_rule: Literal["fixed", "mp"] = Field("fixed", description="fixed: n_factors; mp: eigenvalues above the random-matrix edge")
    n_factors: int = Field(5, ge=1, le=50)
    residual_window: int = Field(60, ge=20, le=252, description="Days of cumulative residual for the AR(1)/OU fit")
    max_ar_coef: float = Field(0.97, gt=0, lt=1, description="Mean-reversion filter b < max (half-life cap)")
    dead_band: float = Field(0.75, ge=0, description="|s| below this gives zero signal")
    clip_s: float = Field(3.0, gt=0)
    sizing: Literal["signal", "inverse_vol"] = "signal"
    neutralize: list[Literal["dollar", "factors", "sector"]] = ["dollar", "factors", "sector"]
    gross_target: float = Field(1.0, gt=0, le=4)
    max_weight: float = Field(0.05, gt=0, le=1)
    vol_target: float | None = Field(None, gt=0, le=1, description="Annualised ex-ante volatility target; None disables")
    max_gross: float = Field(2.0, gt=0, le=6)
    rebalance_days: int = Field(1, ge=1, le=21)
    adjust_rate: float = Field(0.3, gt=0, le=1, description="Partial adjustment toward target (Section 19.3)")
    min_trade_weight: float = Field(0.0005, ge=0)
    max_participation: float = Field(0.05, gt=0, le=1)

    @model_validator(mode="after")
    def _check(self):
        if self.residual_window > self.estimation_window:
            raise ValueError("residual_window must not exceed estimation_window")
        return self


class StatArbConfig(BaseModel):
    params: StatArbParams = StatArbParams()
    search: dict[str, list] = Field(default_factory=lambda: {
        "n_factors": [3, 5, 8], "residual_window": [40, 60], "dead_band": [0.75, 1.25], "adjust_rate": [0.3]})
    search_mode: Literal["grid", "random"] = "grid"
    experimental: dict[str, list] = Field(default_factory=lambda: {"sizing": ["inverse_vol"], "factor_rule": ["mp"]},
                                          description="Variants run alongside the selected baseline and reported separately")
