"""Backlog idea #95322 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto57328_amihud_regime; sp4_lead_lag_44063.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95322
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto57328_amihud_regime; sp4_lead_lag_44063."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DIA", "TQQQ", "IEF", "HYG", "QQQ", "SHY", "TLT", "SPY"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['DIA', 'TQQQ', 'IEF'], 'params': {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 63, 'lookback': 252, 'q': 0.99, 'mode': 'avoid', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'TLT', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
