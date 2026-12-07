"""Market intraday momentum (Gao, Han, Li & Zhou, JFE 2018), on hourly bars."""
import numpy as np
import pandas as pd

from autotrader import intraday
from autotrader.strategy import MarketData, Strategy


class IntradayMomentumSPY(Strategy):
    description = ("The first hour's move (yesterday's close to 10:30) predicts the last half hour: "
                   "go long/short SPY for the final 30 minutes in the direction of the morning move, "
                   "flat at the close. Optional filter: skip days whose morning move is tiny.")
    source = ("Gao, Han, Li & Zhou, 'Market Intraday Momentum', Journal of Financial Economics 129(2), 2018 "
              "(1993-2013 SPY, out-of-sample R^2 > 1%; attributed to late-day hedging by option dealers "
              "and to informed traders who trade late)")
    url = "https://www3.nd.edu/~zda/intramom.pdf"
    symbols = ["SPY"]
    timeframe = "1h"
    params = {"min_move": 0.0}

    def weights(self, data: MarketData) -> pd.DataFrame:
        c = data.close
        idx = c.index
        # close of the first hourly bar (09:30-10:30), carried through the day
        fc = c[intraday.first_bar_mask(idx)]
        fc.index = fc.index.normalize()
        first_close = fc.reindex(idx.normalize()).set_axis(idx)
        morning = first_close / intraday.prev_session_close(data) - 1
        # decide at the close of the second-to-last bar (15:30 on a full day) -> hold the last bar
        last = intraday.last_bar_mask(idx)
        nxt_last = np.r_[last[1:], False]
        m = intraday.minute_of_day(idx).values
        decide = nxt_last & (m >= 690)               # never on the morning bars of a half day
        sig = np.sign(morning).where(morning.abs() > self.params["min_move"], 0.0)
        return sig.where(pd.Series(decide, index=idx), 0.0, axis=0).fillna(0.0)
