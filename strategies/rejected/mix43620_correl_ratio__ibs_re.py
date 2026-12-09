"""Backlog idea #43620 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_correlation_regime_28617; sp1_ratio_regime_23813; sp1_ibs_reversion_19931.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43620
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_correlation_regime_28617; sp1_ratio_regime_23813; sp1_ibs_reversion_19931."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH", "SHY", "QQQ", "IEF", "TQQQ"]
    trade_symbols = ["SMH", "SHY", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'SHY', 'n': 10, 'lookback': 252, 'q': 0.85, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'XLK', 'TQQQ'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 120, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
