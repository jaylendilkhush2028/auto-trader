"""Backlog idea #109038 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp6_amihud_regime_68191; auto57623_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 109038
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp6_amihud_regime_68191; auto57623_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "DIA", "SHY", "TQQQ", "HYG", "XLK", "IEF", "TLT"]
    trade_symbols = ["TQQQ", "SHY", "TLT"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['SPY', 'DIA', 'SHY', 'TQQQ'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 21, 'lookback': 126, 'q': 0.75, 'mode': 'rebound', 'trend': 0, 'freq': 'W', 'fast': 1}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TQQQ', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
