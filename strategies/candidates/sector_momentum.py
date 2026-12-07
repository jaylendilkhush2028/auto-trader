import pandas as pd

from autotrader.indicators import month_end_mask
from autotrader.strategy import MarketData, Strategy

SECTORS = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]


class SectorMomentum(Strategy):
    description = ("Sector rotation: each month hold the 3 SPDR sectors with the best 6-month return, "
                   "only if each is above its 200-day SMA (otherwise that slot sits in cash).")
    source = "Moskowitz & Grinblatt, 'Do Industries Explain Momentum?' (1999); Faber, 'Relative Strength Strategies' (2010)"
    symbols = SECTORS
    params = {"lookback": 126, "top": 3, "trend": 200}

    def weights(self, data: MarketData) -> pd.DataFrame:
        c, p = data.close, self.params
        mom = c.pct_change(p["lookback"])
        rank = mom.rank(axis=1, ascending=False)
        pick = (rank <= p["top"]) & (c > c.rolling(p["trend"]).mean())
        w = pick.astype(float) / p["top"]
        w[mom.isna()] = 0.0
        me = month_end_mask(c.index)
        return w.where(me).ffill().fillna(0.0)
