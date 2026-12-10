"""Backlog idea #110562 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix54673_ibs_reversion; sp2_breadth_regime_34030 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 110562
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix54673_ibs_reversion; sp2_breadth_regime_34030 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "XLK"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'exit': 0.64}, 'overlays': ['time_exit'], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'XLK', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 100, 'threshold': 0.4, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = ['crash_vol']
