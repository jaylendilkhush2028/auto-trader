import numpy as np
import pandas as pd

from autotrader.indicators import hold_until, rsi
from autotrader.strategy import MarketData, Strategy


class RSI2MeanReversion(Strategy):
    description = ("Connors RSI(2): buy index ETFs on short-term oversold dips (RSI(2) < 10) while in a "
                   "long-term uptrend (close > 200-day SMA); exit when close > 5-day SMA.")
    source = "Larry Connors & Cesar Alvarez, 'Short Term Trading Strategies That Work' (2008)"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    params = {"rsi_len": 2, "entry": 10, "trend": 200, "exit_sma": 5}

    def weights(self, data: MarketData) -> pd.DataFrame:
        c, p = data.close, self.params
        r = rsi(c, p["rsi_len"])
        entry = (r < p["entry"]) & (c > c.rolling(p["trend"]).mean())
        exit_ = c > c.rolling(p["exit_sma"]).mean()
        pos = hold_until(entry, exit_)
        return pos * (1.0 / len(self.symbols))
