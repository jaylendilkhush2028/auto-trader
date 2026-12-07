import pandas as pd

from autotrader.indicators import month_end_mask
from autotrader.strategy import MarketData, Strategy


class GTAATrend(Strategy):
    description = ("Faber's tactical asset allocation: 5 asset classes at 20% each, held only while above "
                   "their 10-month (210-day) SMA, checked monthly; otherwise cash.")
    source = "Mebane Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007)"
    symbols = ["SPY", "EFA", "IEF", "DBC", "VNQ"]
    params = {"sma": 210}

    def weights(self, data: MarketData) -> pd.DataFrame:
        c = data.close
        sma = c.rolling(self.params["sma"]).mean()
        w = (c > sma).astype(float) / len(self.symbols)
        w[sma.isna()] = 0.0
        return w.where(month_end_mask(c.index)).ffill().fillna(0.0)
