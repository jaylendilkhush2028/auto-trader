import pandas as pd

from autotrader.indicators import days_to_month_end
from autotrader.strategy import MarketData, Strategy


class TreasuryMonthEnd(Strategy):
    description = ("Hold long Treasuries (TLT) only over the last few trading days of each month, when "
                   "index-extension and insurer rebalancing demand pushes coupon Treasuries up; cash otherwise.")
    source = ("Hartley & Schwarz, 'Predictable End-of-Month Treasury Returns' (2019) "
              "https://rodneywhitecenter.wharton.upenn.edu/wp-content/uploads/2019/12/17-19.Schwarz.pdf")
    symbols = ["TLT"]
    params = {"last_days": 4}

    def weights(self, data: MarketData) -> pd.DataFrame:
        c = data.close
        left = days_to_month_end(c.index)
        # Weight set at close t earns day t+1's return. Holding while 1..N days remain
        # after today captures the returns of the month's final N trading days.
        on = ((left >= 1) & (left <= self.params["last_days"])).astype(float)
        return pd.DataFrame({col: on for col in c.columns}, index=c.index)
