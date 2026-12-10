"""Betting against correlation with sector ETFs, beta-targeted (Asness, Frazzini, Gormsen & Pedersen, JFE 2020)."""
import numpy as np
import pandas as pd

from autotrader.indicators import days_to_month_end
from autotrader.strategy import MarketData, Strategy

SECTORS = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]


class BacSectors(Strategy):
    description = ("Betting against correlation: assets with low correlation to the market earn more than "
                   "their risk suggests (leverage constraints, not just lottery demand). Each month rank the 9 "
                   "sector ETFs by 1-year daily correlation with SPY, hold the 4 least correlated with "
                   "inverse-volatility weights, and add SSO (2x SPY) so the portfolio beta is 1 at total weight "
                   "1; IEF when SPY is below its 200-day average. Unlike betting against beta, volatility does "
                   "not enter the ranking.")
    source = "https://doi.org/10.1016/j.jfineco.2019.07.003"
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
        rank = corr.rank(axis=1, ascending=True, method="first")
        pick = (rank <= p["top_k"]) & corr.notna()
        inv = (1.0 / vol).where(pick)
        basket = inv.div(inv.sum(axis=1), axis=0).fillna(0.0)          # inverse-vol weights within the picks
        beta = (corr * vol.div(mvol, axis=0)).where(pick)
        basket_beta = (basket * beta.fillna(0.0)).sum(axis=1)
        # x of the basket + (1-x) of SSO (beta 2): x*b + 2*(1-x) = 1 -> x = 1 / (2 - b)
        x = (1.0 / (2.0 - basket_beta)).clip(0.0, 1.0)
        risk_on = c["SPY"] > c["SPY"].rolling(p["trend"]).mean()
        w = pd.DataFrame(0.0, index=c.index, columns=c.columns)
        w[SECTORS] = basket.mul(x * risk_on, axis=0)
        w["SSO"] = (1.0 - x) * risk_on
        w["IEF"] = (~risk_on).astype(float)
        enough = corr.notna().sum(axis=1) >= p["top_k"]
        w = w.where(enough, 0.0, axis=0)
        me = days_to_month_end(c.index) == 0
        return w.where(me, np.nan).ffill().fillna(0.0)
