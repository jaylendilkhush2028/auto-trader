import pandas as pd

from autotrader.strategy import MarketData, Strategy


class StressReversal(Strategy):
    description = ("Correlated-stress reversal: when Treasuries (IEF) rise on the same day a risk asset "
                   "(SPY, GLD or USO) falls, buy SPY at the close and hold one day; size = share of the "
                   "three stress signals firing.")
    source = "Quantpedia, 'Short-Term Correlated Stress Reversal Trading' https://quantpedia.com/short-term-correlated-stress-reversal-trading/"
    symbols = ["SPY", "IEF", "GLD", "USO"]
    params = {"threshold": 0.0}

    def weights(self, data: MarketData) -> pd.DataFrame:
        c = data.close
        r = c.pct_change()
        out = pd.DataFrame(0.0, index=c.index, columns=c.columns)
        if "SPY" not in c or "IEF" not in c:
            return out
        th = self.params["threshold"]
        flight = r["IEF"] > th
        risk = [s for s in ("SPY", "GLD", "USO") if s in c]
        hits = sum((flight & (r[s] < -th)).astype(float) for s in risk)
        out["SPY"] = hits / 3.0
        return out
