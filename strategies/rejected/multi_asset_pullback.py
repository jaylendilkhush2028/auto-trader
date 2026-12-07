import pandas as pd

from autotrader.strategy import MarketData, Strategy


class MultiAssetPullback(Strategy):
    description = ("Buy any of six cross-asset ETFs that is above its 200-day SMA after three straight "
                   "down closes; hold one day; split capital equally across active signals.")
    source = ("Quantpedia, 'Multi-Asset Pullback Strategy Discovery' (2026) "
              "https://quantpedia.com/testing-an-ai-assisted-research-workflow-for-multi-asset-pullback-strategy-discovery/")
    symbols = ["SPY", "EEM", "IEF", "FXE", "GLD", "DBC"]
    params = {"sma": 200, "down_days": 3}

    def weights(self, data: MarketData) -> pd.DataFrame:
        c = data.close
        sma = c.rolling(self.params["sma"]).mean()
        down = (c.diff() < 0).astype(int)
        streak = down.rolling(self.params["down_days"]).sum() == self.params["down_days"]
        sig = (streak & (c > sma)).astype(float)
        n = sig.sum(axis=1)
        return sig.div(n.where(n > 0, 1.0), axis=0)
