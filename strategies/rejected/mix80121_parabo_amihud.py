"""Backlog idea #80121 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: c5_parabolic_sar_tqqq_0p01_0p1; auto57530_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 80121
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: c5_parabolic_sar_tqqq_0p01_0p1; auto57530_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "DIA", "SHY", "TLT"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'parts': [{'family': 'parabolic_sar', 'symbols': ['TQQQ'], 'params': {'af': 0.01, 'amax': 0.1}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['DIA', 'TQQQ', 'SHY', 'TLT'], 'params': {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 42, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 100, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
