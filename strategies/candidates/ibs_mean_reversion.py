import pandas as pd

from autotrader.indicators import hold_until
from autotrader.strategy import MarketData, Strategy


class IBSMeanReversion(Strategy):
    description = ("Internal Bar Strength: buy index ETFs that close near the day's low (IBS < 0.2), "
                   "exit when they close near the high (IBS > 0.8) or after 5 days.")
    source = "Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014)"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    params = {"entry": 0.2, "exit": 0.8, "max_hold": 5}

    def weights(self, data: MarketData) -> pd.DataFrame:
        rng = (data.high - data.low).replace(0, float("nan"))
        ibs = (data.close - data.low) / rng
        pos = hold_until(ibs < self.params["entry"], ibs > self.params["exit"], self.params["max_hold"])
        return pos * (1.0 / len(self.symbols))
