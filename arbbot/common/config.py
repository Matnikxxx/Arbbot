"""Strategy-neutral configuration: universe, periods, capital, costs and research limits.

Strategy parameters live in arbbot/pairs/config.py and arbbot/statarb/config.py.
"""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path

from pydantic import BaseModel, Field, field_validator, model_validator


class Period(BaseModel):
    start: date
    end: date

    @model_validator(mode="after")
    def _order(self):
        if self.end <= self.start:
            raise ValueError("period end must be after start")
        return self


class Periods(BaseModel):
    """Chronological research splits. Test is untouched during selection; forward is monitoring only."""
    train: Period = Period(start=date(2016, 1, 1), end=date(2020, 12, 31))
    validation: Period = Period(start=date(2021, 1, 1), end=date(2022, 12, 31))
    test: Period = Period(start=date(2023, 1, 1), end=date(2025, 12, 31))
    forward: Period = Period(start=date(2026, 1, 1), end=date(2026, 12, 31))
    warmup_days: int = Field(400, ge=60, le=2000, description="Calendar days of history loaded before a phase for estimation only")

    @model_validator(mode="after")
    def _chronological(self):
        seq = [self.train, self.validation, self.test, self.forward]
        for a, b in zip(seq, seq[1:]):
            if b.start <= a.end:
                raise ValueError("periods must be chronological and non-overlapping")
        return self


class UniverseFilters(BaseModel):
    min_price: float = Field(5.0, ge=0)
    min_dollar_volume: float = Field(20e6, ge=0, description="Average daily dollar volume, USD")
    min_history_days: int = Field(504, ge=20)
    min_observations: int = Field(400, ge=20)
    max_missing_pct: float = Field(0.02, ge=0, le=1)
    include_sectors: list[str] = []
    exclude_sectors: list[str] = []
    max_size: int = Field(200, ge=2, le=3000)


class UniverseConfig(BaseModel):
    source: str = Field("csv:configs/universes/us_largecap.csv",
                        description="csv:<path> | exchange:<NASDAQ|NYSE> | symbols:<A,B,...>")
    filters: UniverseFilters = UniverseFilters()

    @field_validator("source")
    @classmethod
    def _src(cls, v):
        if not v.split(":", 1)[0] in {"csv", "exchange", "symbols"} or ":" not in v:
            raise ValueError("source must be csv:<path>, exchange:<name> or symbols:<list>")
        return v


class CostScenario(BaseModel):
    """All values are assumptions unless sourced from a broker. bps are per dollar traded."""
    commission_per_share: float = Field(0.0, ge=0)
    half_spread_bps: float = Field(2.0, ge=0)
    slippage_bps: float = Field(1.0, ge=0)
    impact_bps_at_1pct_adv: float = Field(5.0, ge=0, description="Square-root impact: bps x sqrt(participation/1%)")
    borrow_bps_annual: float = Field(50.0, ge=0, description="General-collateral borrow fee on short market value")
    hard_to_borrow: dict[str, float] = Field({}, description="symbol -> annual borrow bps override")
    not_shortable: list[str] = []


DEFAULT_COSTS = {
    "optimistic": CostScenario(half_spread_bps=1.0, slippage_bps=0.5, impact_bps_at_1pct_adv=2.0, borrow_bps_annual=25),
    "base": CostScenario(),
    "conservative": CostScenario(half_spread_bps=4.0, slippage_bps=3.0, impact_bps_at_1pct_adv=10.0, borrow_bps_annual=150),
}


class DataConfig(BaseModel):
    adjust: str = Field("all", pattern="^(all|splits|dividends|none)$")
    max_credits: int = Field(700, ge=0, le=100000, description="Twelve Data credit budget per run")
    adjustment_probe_symbol: str = "KO"


class ResearchConfig(BaseModel):
    universe: UniverseConfig = UniverseConfig()
    periods: Periods = Periods()
    initial_capital: float = Field(1_000_000, gt=0)
    costs: dict[str, CostScenario] = DEFAULT_COSTS
    selection_cost_scenario: str = "base"
    data: DataConfig = DataConfig()
    max_trials: int = Field(60, ge=1, le=2000, description="Cap on configurations evaluated per optimisation")
    random_seed: int = 7
    evaluate_test: bool = Field(True, description="False = development run: train and validation only; "
                                "the test and forward periods are not evaluated or logged as accessed")

    @model_validator(mode="after")
    def _costs(self):
        if self.selection_cost_scenario not in self.costs:
            raise ValueError("selection_cost_scenario must name a cost scenario")
        return self


def load_json(path: str | Path) -> dict:
    return json.loads(Path(path).read_text()) if path else {}


def deep_merge(base: dict, override: dict) -> dict:
    out = dict(base)
    for k, v in (override or {}).items():
        out[k] = deep_merge(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else v
    return out
