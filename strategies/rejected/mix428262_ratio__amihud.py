"""Backlog idea #428262 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix369340_ratio_regime; ix367723_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428262
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix369340_ratio_regime; ix367723_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "QQQ", "SHY", "XLK", "TQQQ", "DIA", "IEF"]
    trade_symbols = ["TQQQ", "SHY", "QQQ"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'SHY', 'XLK', 'TQQQ'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 30, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'amihud_regime', 'symbols': ['DIA', 'QQQ', 'SHY', 'IEF'], 'params': {'gauge': 'DIA', 'risk_on': 'QQQ', 'risk_off': 'SHY', 'n': 21, 'lookback': 504, 'q': 0.99, 'mode': 'rebound', 'trend': 0, 'freq': 'D', 'fast': 1}, 'overlays': [], 'trade_symbols': ['QQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
