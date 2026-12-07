"""VWAP trend following on QQQ (Zarattini & Aziz 2023), 5-minute bars."""
import pandas as pd

from autotrader import intraday
from autotrader.strategy import MarketData, Strategy


class VwapTrendQQQ(Strategy):
    description = ("Long QQQ while the 5-minute close is above the session VWAP, short while below; "
                   "flat at the close. The paper used 1-minute bars; 5-minute bars cut trading costs.")
    source = ("Zarattini & Aziz, 'Volume Weighted Average Price (VWAP): The Holy Grail for Day Trading "
              "Systems', SSRN 2023 (QQQ 2018-2023; trend days persist as institutions work orders "
              "against VWAP). Note an independent QuantConnect replication found the edge far weaker "
              "once realistic costs were charged - included to test exactly that.")
    url = "https://concretumgroup.com/volume-weighted-average-price-vwap-the-holy-grail-for-day-trading-systems/"
    symbols = ["QQQ"]
    timeframe = "5m"
    params = {"skip_first_bars": 1}

    def weights(self, data: MarketData) -> pd.DataFrame:
        c = data.close
        vw = intraday.vwap(data)
        k = c.groupby(c.index.normalize()).cumcount()
        w = (c > vw).astype(float) - (c < vw).astype(float)
        return w.where(pd.Series(k.values >= self.params["skip_first_bars"], index=c.index), 0.0, axis=0)
