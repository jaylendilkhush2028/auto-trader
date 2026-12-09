"""Backlog idea #52958 (amihud_regime). Generated from research/backlog.jsonl.

Step out of stocks when the market turns illiquid (Amihud illiquidity of the index ETF, price move per dollar traded, high versus its own history), optionally back in once liquidity starts to recover | sprint 5 new category: gauge=DIA, risk_on=TQQQ, risk_off=IEF, n=63, lookback=252, q=0.7, mode=avoid, trend=100, freq=D.
Why it might work: liquidity dries up in stress: unexpected rises in market illiquidity go with falling prices now and higher expected returns later, so avoiding the shock and buying its recovery should cut drawdowns.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 52958
    family = "amihud_regime"
    description = "Step out of stocks when the market turns illiquid (Amihud illiquidity of the index ETF, price move per dollar traded, high versus its own history), optionally back in once liquidity starts to recover | sprint 5 new category: gauge=DIA, risk_on=TQQQ, risk_off=IEF, n=63, lookback=252, q=0.7, mode=avoid, trend=100, freq=D."
    source = "Amihud, 'Illiquidity and stock returns: cross-section and time-series effects' (J. Financial Markets 2002) https://doi.org/10.1016/S1386-4181(01)00024-6"
    symbols = ["DIA", "TQQQ", "IEF"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 63, 'lookback': 252, 'q': 0.7, 'mode': 'avoid', 'trend': 100, 'freq': 'D'}
    overlays = []
