import pandas as pd

from autotrader.indicators import month_end_mask
from autotrader.strategy import MarketData, Strategy


class DualMomentum(Strategy):
    description = ("Global Equities Momentum: monthly, hold whichever of SPY / EFA had the higher 12-month "
                   "return, but only if it beat T-bills (SHY); otherwise hold bonds (IEF).")
    source = "Gary Antonacci, 'Dual Momentum Investing' (2014)"
    symbols = ["SPY", "EFA", "SHY", "IEF"]
    params = {"lookback": 252}

    def weights(self, data: MarketData) -> pd.DataFrame:
        c = data.close
        m = c.pct_change(self.params["lookback"])
        w = pd.DataFrame(0.0, index=c.index, columns=c.columns)
        best = m[["SPY", "EFA"]].fillna(-9.0).idxmax(axis=1)
        risk_on = m[["SPY", "EFA"]].max(axis=1) > m["SHY"]
        for sym in ("SPY", "EFA"):
            w.loc[risk_on & (best == sym), sym] = 1.0
        w.loc[~risk_on & m["SHY"].notna(), "IEF"] = 1.0
        w[m["SPY"].isna()] = 0.0
        return w.where(month_end_mask(c.index)).ffill().fillna(0.0)
