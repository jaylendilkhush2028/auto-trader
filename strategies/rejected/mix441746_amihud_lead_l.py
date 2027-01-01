"""Backlog idea #441746 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix374716_amihud_regime; ix383452_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 441746
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix374716_amihud_regime; ix383452_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TQQQ", "TLT", "SHY", "LQD", "IEF", "XLY"]
    trade_symbols = ["TQQQ", "SHY", "IEF"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['QQQ', 'TQQQ', 'TLT', 'SHY'], 'params': {'gauge': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 8, 'lookback': 756, 'q': 0.95, 'mode': 'rebound', 'trend': 250, 'freq': 'W', 'fast': 2}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'IEF', 'XLY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 59, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
