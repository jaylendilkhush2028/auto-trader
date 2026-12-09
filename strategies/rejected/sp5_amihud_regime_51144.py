"""Backlog idea #52928 (amihud_regime). Generated from research/backlog.jsonl.

Step out of stocks when the market turns illiquid (Amihud illiquidity of the index ETF, price move per dollar traded, high versus its own history), optionally back in once liquidity starts to recover | sprint 5 new category: gauge=SPY, risk_on=TQQQ, risk_off=SHY, n=63, lookback=252, q=0.6, mode=rebound, trend=200, freq=D, fast=3.
Why it might work: liquidity dries up in stress: unexpected rises in market illiquidity go with falling prices now and higher expected returns later, so avoiding the shock and buying its recovery should cut drawdowns.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 52928
    family = "amihud_regime"
    description = "Step out of stocks when the market turns illiquid (Amihud illiquidity of the index ETF, price move per dollar traded, high versus its own history), optionally back in once liquidity starts to recover | sprint 5 new category: gauge=SPY, risk_on=TQQQ, risk_off=SHY, n=63, lookback=252, q=0.6, mode=rebound, trend=200, freq=D, fast=3."
    source = "Amihud, 'Illiquidity and stock returns: cross-section and time-series effects' (J. Financial Markets 2002) https://doi.org/10.1016/S1386-4181(01)00024-6"
    symbols = ["SPY", "TQQQ", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 63, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 3}
    overlays = []
