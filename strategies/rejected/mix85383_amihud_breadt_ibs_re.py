"""Backlog idea #85383 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp6_amihud_regime_66483; sp2_breadth_regime_33993; sp1_ibs_reversion_21133.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 85383
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp6_amihud_regime_66483; sp2_breadth_regime_33993; sp1_ibs_reversion_21133."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "TQQQ", "SPY", "QQQ", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "XLK"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'TQQQ', 'SPY'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 10, 'lookback': 252, 'q': 0.75, 'mode': 'avoid', 'trend': 0, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'XLK', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 125, 'threshold': 0.2, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
