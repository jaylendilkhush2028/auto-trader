import numpy as np
import pandas as pd

from autotrader.indicators import hold_until
from autotrader.strategy import MarketData, Strategy


class VolManagedIBS(Strategy):
    description = ("IBS mean reversion on SPY/QQQ/IWM/DIA (buy close near the low, IBS<0.2; exit IBS>0.8 "
                   "or 5 days), but each position is sized by target_vol / 20-day realized vol (capped at "
                   "its 1/4 slot), so exposure shrinks when markets turn violent.")
    source = ("Moreira & Muir, 'Volatility-Managed Portfolios' (J. Finance 2017) "
              "https://www.nber.org/papers/w22208 ; Pagonidis, 'The IBS Effect' (NAAIM 2014)")
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    params = {"entry": 0.2, "exit": 0.8, "max_hold": 5, "vol_window": 20, "target_vol": 0.15}

    def weights(self, data: MarketData) -> pd.DataFrame:
        p = self.params
        rng = (data.high - data.low).replace(0, np.nan)
        ibs = (data.close - data.low) / rng
        pos = hold_until(ibs < p["entry"], ibs > p["exit"], p["max_hold"])
        rv = data.close.pct_change().rolling(p["vol_window"]).std() * np.sqrt(252)
        scale = (p["target_vol"] / rv).clip(upper=1.0).fillna(0.0)
        return pos * scale / len(self.symbols)
