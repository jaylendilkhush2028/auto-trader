"""Low realized-skewness rotation across sector ETFs (Amaya, Christoffersen, Jacobs & Vasquez, JFE 2015)."""
import numpy as np
import pandas as pd

from autotrader.indicators import days_to_month_end
from autotrader.strategy import MarketData, Strategy

SECTORS = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]


class LowSkewSectors(Strategy):
    description = ("Each month hold the 3 sector ETFs with the most negative skewness of daily returns over the "
                   "past 6 months, but only those also above their own 200-day average (rest in IEF). Investors "
                   "overpay for lottery-like positive skew, so low-skew assets earn more.")
    source = "https://doi.org/10.1016/j.jfineco.2015.05.009"
    symbols = SECTORS + ["IEF"]
    params = {"lookback": 126, "top_k": 3, "trend": 200}

    def weights(self, data: MarketData) -> pd.DataFrame:
        p = self.params
        c = data.close
        r = c[SECTORS].pct_change()
        skew = r.rolling(p["lookback"], min_periods=p["lookback"]).skew()
        rank = skew.rank(axis=1, ascending=True, method="first")
        pick = (rank <= p["top_k"]) & skew.notna()
        up = c[SECTORS] > c[SECTORS].rolling(p["trend"]).mean()
        w = pd.DataFrame(0.0, index=c.index, columns=c.columns)
        w[SECTORS] = (pick & up).astype(float) / p["top_k"]
        enough = skew.notna().sum(axis=1) >= p["top_k"]
        w["IEF"] = (1.0 - w[SECTORS].sum(axis=1)).where(enough, 0.0)
        w = w.where(enough, 0.0, axis=0)
        me = days_to_month_end(c.index) == 0
        return w.where(me, np.nan).ffill().fillna(0.0)
