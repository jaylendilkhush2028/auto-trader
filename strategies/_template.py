"""TEMPLATE for new strategies. Copy to strategies/candidates/<snake_case_name>.py.

Rules:
- One Strategy subclass per file. The file name is the strategy's id.
- weights(data) returns target weights (dates x symbols) decided at each close.
  The engine trades them on the next bar, so using today's close is NOT look-ahead.
  Never use .shift(-n) or any future data.
- Sum of |weights| per day <= 1. Only trade symbols in config/settings.yaml
  universe unless you list them in `symbols` (they get downloaded automatically).
- Fill in description + source (link to the paper/blog) for the research log.
"""
import pandas as pd

from autotrader.strategy import MarketData, Strategy


class MyStrategy(Strategy):
    description = "One sentence on the edge and the rules."
    source = "https://..."
    symbols = ["SPY"]
    params = {"lookback": 20}

    def weights(self, data: MarketData) -> pd.DataFrame:
        c = data.close
        sma = c.rolling(self.params["lookback"]).mean()
        return (c > sma).astype(float)
