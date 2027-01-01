"""Backlog idea #378156 (amihud_regime). Generated from research/backlog.jsonl.

Step out of stocks when the market turns illiquid (Amihud illiquidity of the index ETF, price move per dollar traded, high versus its own history), optionally back in once liquidity starts to recover | slight adjustment: n 42 -> 52; + crash vol exit.
Why it might work: liquidity dries up in stress: unexpected rises in market illiquidity go with falling prices now and higher expected returns later, so avoiding the shock and buying its recovery should cut drawdowns.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 378156
    family = "amihud_regime"
    description = "Step out of stocks when the market turns illiquid (Amihud illiquidity of the index ETF, price move per dollar traded, high versus its own history), optionally back in once liquidity starts to recover | slight adjustment: n 42 -> 52; + crash vol exit."
    source = "Amihud, 'Illiquidity and stock returns: cross-section and time-series effects' (J. Financial Markets 2002) https://doi.org/10.1016/S1386-4181(01)00024-6"
    symbols = ["DIA", "XLK", "TLT"]
    trade_symbols = ["XLK", "TLT"]
    params = {'gauge': 'DIA', 'risk_on': 'XLK', 'risk_off': 'TLT', 'n': 52, 'lookback': 756, 'q': 0.85, 'mode': 'rebound', 'trend': 100, 'freq': 'D', 'fast': 5}
    overlays = ['crash_vol']
