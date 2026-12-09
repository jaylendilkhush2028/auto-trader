"""Betting against beta with sector ETFs, long-only and beta-targeted (Frazzini & Pedersen, JFE 2014)."""
import numpy as np
import pandas as pd

from autotrader.indicators import days_to_month_end
from autotrader.strategy import MarketData, Strategy

SECTORS = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]


class BabSectors(Strategy):
    description = ("Each month estimate every sector ETF's beta to SPY (Frazzini-Pedersen: 1-year correlation x "
                   "3-month volatility ratio, shrunk 0.6/0.4 to 1). Hold the 4 lowest-beta sectors equally and "
                   "use SSO (2x SPY) for the rest so the portfolio beta is 1 at total weight 1 (the paper's "
                   "levered low-beta leg); IEF instead when SPY is below its 200-day average. Leverage-constrained investors bid up high-beta assets, so low beta earns "
                   "more per unit of risk.")
    source = "https://doi.org/10.1016/j.jfineco.2013.10.005"
    symbols = SECTORS + ["SPY", "SSO", "IEF"]
    leverage = 2
    params = {"corr_n": 252, "vol_n": 63, "top_k": 4, "trend": 200}

    def weights(self, data: MarketData) -> pd.DataFrame:
        p = self.params
        c = data.close
        r = c[SECTORS + ["SPY"]].pct_change()
        m = r["SPY"]
        corr = r[SECTORS].rolling(p["corr_n"], min_periods=p["corr_n"]).corr(m)
        vol = r[SECTORS].rolling(p["vol_n"]).std()
        mvol = m.rolling(p["vol_n"]).std()
        beta = 0.6 * corr * vol.div(mvol, axis=0) + 0.4
        rank = beta.rank(axis=1, ascending=True, method="first")
        pick = (rank <= p["top_k"]) & beta.notna()
        low_beta = beta.where(pick).mean(axis=1)
        # x of the low-beta basket + (1-x) of SSO (beta 2): x*low_beta + 2*(1-x) = 1 -> x = 1 / (2 - low_beta)
        x = (1.0 / (2.0 - low_beta)).clip(0.0, 1.0)
        risk_on = c["SPY"] > c["SPY"].rolling(p["trend"]).mean()
        w = pd.DataFrame(0.0, index=c.index, columns=c.columns)
        w[SECTORS] = pick.astype(float).div(p["top_k"]).mul(x * risk_on, axis=0)
        w["SSO"] = (1.0 - x) * risk_on
        enough = beta.notna().sum(axis=1) >= p["top_k"]
        w["IEF"] = (~risk_on).astype(float)
        w = w.where(enough, 0.0, axis=0)
        me = days_to_month_end(c.index) == 0
        return w.where(me, np.nan).ffill().fillna(0.0)
