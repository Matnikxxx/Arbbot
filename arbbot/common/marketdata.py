"""Aligned OHLCV panels shared by both strategy engines (strategy-neutral)."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd


@dataclass
class MarketData:
    closes: pd.DataFrame
    opens: pd.DataFrame
    volumes: pd.DataFrame
    info: pd.DataFrame  # index symbol; columns sector, industry, name

    def __post_init__(self):
        self.ffclose = self.closes.ffill()
        self.adv = (self.closes * self.volumes).rolling(20, min_periods=5).mean()
        r = np.log(self.closes).diff()
        self.market = r.mean(axis=1)
