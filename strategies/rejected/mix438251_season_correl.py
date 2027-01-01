"""Backlog idea #438251 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp23_seasonal_switch_432471; sp23_correlation_regime_432218.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 438251
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp23_seasonal_switch_432471; sp23_correlation_regime_432218."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "IEF", "SPY", "SHY", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH", "DIA", "GLD", "TQQQ"]
    trade_symbols = ["QQQ", "TLT", "TQQQ"]
    params = {'parts': [{'family': 'seasonal_switch', 'symbols': ['QQQ', 'IEF', 'SPY', 'SHY', 'TLT'], 'params': {'risky': ['QQQ'], 'safe': ['TLT'], 'months': [10, 11, 12, 1, 2, 3, 4, 5, 6, 7]}, 'overlays': [], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH', 'IEF', 'DIA', 'SHY', 'GLD', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 17, 'lookback': 252, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
