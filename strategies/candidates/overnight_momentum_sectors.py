"""Overnight-return momentum across sector ETFs (Lou, Polk & Skouras, JFE 2019)."""
import numpy as np
import pandas as pd

from autotrader.indicators import days_to_month_end
from autotrader.strategy import MarketData, Strategy

SECTORS = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]


class OvernightMomentumSectors(Strategy):
    description = ("Rank the 9 sector ETFs by their summed close-to-open (overnight) log returns over the past "
                   "12 months; at each month end hold the top 3 equally while SPY is above its 200-day average, "
                   "otherwise hold IEF. Overnight momentum persists because the same investor clienteles keep "
                   "trading at the open.")
    source = "https://personal.lse.ac.uk/polk/research/TugOfWar.pdf"
    symbols = SECTORS + ["SPY", "IEF"]
    params = {"lookback": 252, "top_k": 3, "trend": 200}

    def weights(self, data: MarketData) -> pd.DataFrame:
        p = self.params
        c, o = data.close, data.open
        night = np.log(o[SECTORS] / c[SECTORS].shift(1))
        score = night.rolling(p["lookback"], min_periods=int(p["lookback"] * 0.9)).sum()
        rank = score.rank(axis=1, ascending=False, method="first")
        pick = ((rank <= p["top_k"]) & score.notna()).astype(float) / p["top_k"]
        risk_on = c["SPY"] > c["SPY"].rolling(p["trend"]).mean()
        w = pd.DataFrame(0.0, index=c.index, columns=c.columns)
        w[SECTORS] = pick.mul(risk_on.astype(float), axis=0)
        enough = score.notna().sum(axis=1) >= p["top_k"]
        w["IEF"] = ((~risk_on) & enough).astype(float)
        w = w.where(enough, 0.0, axis=0)
        me = days_to_month_end(c.index) == 0
        return w.where(me, np.nan).ffill().fillna(0.0)
