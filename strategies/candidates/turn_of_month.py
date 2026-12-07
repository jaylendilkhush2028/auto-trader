import pandas as pd

from autotrader.indicators import days_to_month_end
from autotrader.strategy import MarketData, Strategy


class TurnOfMonth(Strategy):
    description = ("Turn-of-the-month effect: hold SPY from the close of the 2nd-to-last trading day of the "
                   "month through the 3rd trading day of the next month; cash otherwise.")
    source = "Lakonishok & Smidt (1988); McConnell & Xu, 'Equity Returns at the Turn of the Month' (2008)"
    symbols = ["SPY"]
    params = {"days_before": 2, "days_after": 3}

    def weights(self, data: MarketData) -> pd.DataFrame:
        idx = data.close.index
        s = pd.Series(idx, index=idx)
        ym = idx.to_period("M")
        n_from_start = s.groupby(ym).cumcount() + 1                 # 1 = first trading day
        n_from_end = days_to_month_end(idx) + 1                     # 1 = last trading day
        # weight decided at close t is held during t+1
        hold = (n_from_end <= self.params["days_before"]) | (n_from_start < self.params["days_after"])
        return pd.DataFrame({"SPY": hold.astype(float).values}, index=idx)
