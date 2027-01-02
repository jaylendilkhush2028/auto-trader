"""Backlog idea #513136 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_ratio_xly_xlp_50_tqqq_shy; auto486348_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 513136
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_ratio_xly_xlp_50_tqqq_shy; auto486348_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLY", "XLP", "TQQQ", "SHY", "XLK", "XLF", "XLE", "XLV", "XLI", "XLU", "XLB", "QQQ", "IEF", "GLD"]
    trade_symbols = ["TQQQ", "SHY", "GLD"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'TQQQ', 'SHY'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
