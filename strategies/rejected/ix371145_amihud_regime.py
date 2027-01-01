"""Backlog idea #371145 (amihud_regime). Generated from research/backlog.jsonl.

Step out of stocks when the market turns illiquid (Amihud illiquidity of the index ETF, price move per dollar traded, high versus its own history), optionally back in once liquidity starts to recover | slight adjustment: + kelly exit.
Why it might work: liquidity dries up in stress: unexpected rises in market illiquidity go with falling prices now and higher expected returns later, so avoiding the shock and buying its recovery should cut drawdowns.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371145
    family = "amihud_regime"
    description = "Step out of stocks when the market turns illiquid (Amihud illiquidity of the index ETF, price move per dollar traded, high versus its own history), optionally back in once liquidity starts to recover | slight adjustment: + kelly exit."
    source = "Amihud, 'Illiquidity and stock returns: cross-section and time-series effects' (J. Financial Markets 2002) https://doi.org/10.1016/S1386-4181(01)00024-6"
    symbols = ["SPY", "QQQ", "GLD"]
    trade_symbols = ["QQQ", "GLD"]
    params = {'gauge': 'SPY', 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 10, 'lookback': 756, 'q': 0.85, 'mode': 'rebound', 'trend': 0, 'freq': 'D', 'fast': 2}
    overlays = ['vol_target', 'kelly']
