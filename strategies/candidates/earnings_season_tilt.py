"""Earnings-season tilt: more equity risk while most companies report (Savor & Wilson, JF 2016)."""
import numpy as np
import pandas as pd

from autotrader.indicators import next_trading_day
from autotrader.strategy import MarketData, Strategy


class EarningsSeasonTilt(Strategy):
    description = ("Savor & Wilson (JF 2016) find that stocks earn far more in months when they announce earnings, "
                   "because announcements carry market-wide news that investors demand a premium to bear. Most "
                   "US companies report from about the 8th of January/April/July/October to about the 20th of "
                   "the following month. Hold SSO (2x SPY) through that window and SPY otherwise; when SPY is "
                   "below its 200-day average hold SPY in the window and IEF outside it.")
    source = "https://doi.org/10.1111/jofi.12361"
    symbols = ["SPY", "SSO", "IEF"]
    leverage = 2
    params = {"start_day": 8, "end_day": 20, "trend": 200}

    def weights(self, data: MarketData) -> pd.DataFrame:
        p = self.params
        c = data.close
        nxt = next_trading_day(c.index)          # weights decided at close t are held on the next session
        m, d = np.asarray(nxt.month), np.asarray(nxt.day)
        first = np.isin(m, [1, 4, 7, 10]) & (d >= p["start_day"])
        second = np.isin(m, [2, 5, 8, 11]) & (d <= p["end_day"])
        season = pd.Series(first | second, index=c.index)
        up = c["SPY"] > c["SPY"].rolling(p["trend"]).mean()
        w = pd.DataFrame(0.0, index=c.index, columns=c.columns)
        w["SSO"] = (season & up).astype(float)
        w["SPY"] = ((~season & up) | (season & ~up)).astype(float)
        w["IEF"] = (~season & ~up).astype(float)
        ready = c["SPY"].rolling(p["trend"]).mean().notna()
        return w.where(ready, 0.0, axis=0)
