import numpy as np
import pandas as pd

from autotrader.indicators import next_trading_day, nyse_holidays
from autotrader.strategy import MarketData, Strategy


class PreHoliday(Strategy):
    description = ("Hold SPY and QQQ (50/50) only on the last session before each NYSE holiday, when "
                   "short covering and holiday optimism lift stocks; cash on every other day.")
    source = ("Ariel, 'High Stock Returns before Holidays' (J. Finance 1990); Quantpedia 'Pre-Holiday Effect' "
              "https://quantpedia.com/strategies/pre-holiday-effect")
    symbols = ["SPY", "QQQ"]
    params = {}

    def weights(self, data: MarketData) -> pd.DataFrame:
        c = data.close
        idx = c.index
        hols = nyse_holidays()
        t1 = next_trading_day(idx)                 # the session we would be holding over
        t2 = next_trading_day(t1)                  # the session after that
        # t1 is a pre-holiday session if a holiday falls between t1 and t2
        gap_has_holiday = np.array([((hols > a) & (hols < b)).any() for a, b in zip(t1, t2)])
        w = pd.Series(gap_has_holiday.astype(float), index=idx) / len(self.symbols)
        return pd.DataFrame({col: w for col in c.columns}, index=idx)
