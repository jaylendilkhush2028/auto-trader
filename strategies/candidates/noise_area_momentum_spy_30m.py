"""Noise-area intraday momentum on SPY (Zarattini, Aziz & Barbon 2024), 30-minute checks."""
import numpy as np
import pandas as pd

from autotrader import intraday
from autotrader.strategy import MarketData, Strategy


class NoiseAreaMomentumSPY(Strategy):
    description = ("Each half hour, long SPY above the 'noise area' (today's open/yesterday's close +/- the "
                   "average 14-day move from the open at that time of day), short below it; trailing stop "
                   "at the band or VWAP; size = 2% daily vol target / 14-day vol, capped at 1x; flat at the close.")
    source = ("Zarattini, Aziz & Barbon, 'Beat the Market: An Effective Intraday Momentum Strategy for "
              "S&P500 ETF (SPY)', Swiss Finance Institute RP 24-97 (2007-2024, Sharpe 1.33 after costs; "
              "momentum from dealer gamma hedging and late-day institutional flows)")
    url = "https://ideas.repec.org/p/chf/rpseri/rp2497.html"
    symbols = ["SPY"]
    timeframe = "30m"
    params = {"lookback": 14, "vol_target": 0.02, "first_check": 600}   # first trade decided at 10:00

    def weights(self, data: MarketData) -> pd.DataFrame:
        n = self.params["lookback"]
        c = data.close
        idx = c.index
        day = idx.normalize()
        tod = intraday.minute_of_day(idx).values
        op = intraday.session_open(data)
        move = (c / op - 1).abs()
        # sigma(time of day) = mean |move from open| at the same bar over the previous n days (not today)
        sigma = move.groupby(tod).transform(lambda s: s.shift(1).rolling(n, min_periods=n).mean())
        pc = intraday.prev_session_close(data)
        upper = np.maximum(op, pc) * (1 + sigma)
        lower = np.minimum(op, pc) * (1 - sigma)
        vw = intraday.vwap(data)
        dc = intraday.daily_closes(data)
        vol = dc.pct_change().rolling(n, min_periods=n).std().shift(1)          # up to yesterday
        size = (self.params["vol_target"] / vol).clip(upper=1.0).reindex(day).set_axis(idx)
        last = intraday.last_bar_mask(idx)
        out = pd.DataFrame(0.0, index=idx, columns=c.columns)
        for sym in c.columns:
            cs, up, lo, vv = c[sym].values, upper[sym].values, lower[sym].values, vw[sym].values
            pos = np.zeros(len(cs))
            p = 0.0
            for i in range(len(cs)):
                # bar i ends at tod+30; its close is the check at that time
                if i and day[i] != day[i - 1]:
                    p = 0.0
                if np.isnan(up[i]) or np.isnan(lo[i]) or tod[i] + 30 < self.params["first_check"] or last[i]:
                    p = 0.0 if last[i] else p
                    pos[i] = p
                    continue
                if cs[i] > up[i]:
                    p = 1.0
                elif cs[i] < lo[i]:
                    p = -1.0
                elif p > 0 and cs[i] < max(up[i], vv[i]):
                    p = 0.0
                elif p < 0 and cs[i] > min(lo[i], vv[i]):
                    p = 0.0
                pos[i] = p
            out[sym] = pos * size[sym].fillna(0.0).values
        return out
