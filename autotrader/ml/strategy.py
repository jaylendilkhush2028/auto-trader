"""Base class for generated ML strategies. A generated file only sets `params`."""
from __future__ import annotations

import pandas as pd

from ..strategy import MarketData, Strategy
from . import engine


class MLStrategy(Strategy):
    """Walk-forward neural-net strategy.

    Every backtest day is predicted by a network trained ONLY on earlier data
    (retrained every `refit_months`), so the pipeline's backtest of this strategy is
    out-of-sample for the network, and live signals use exactly the same code.
    """

    rebalance = "daily"

    def weights(self, data: MarketData) -> pd.DataFrame:
        p = engine.full_params(self.params)
        ds = engine.build(data, p)
        w = engine.to_weights(engine.walk_forward(ds, p), ds, p)
        out = pd.DataFrame(0.0, index=data.close.index, columns=data.close.columns)
        out[ds.trade] = w
        return out
