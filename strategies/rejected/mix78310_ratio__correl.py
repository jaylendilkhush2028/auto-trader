"""Backlog idea #78310 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_ratio_regime_22604; sp5_correlation_regime_50134.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 78310
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_ratio_regime_22604; sp5_correlation_regime_50134."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "XLK", "TLT", "SHY", "GLD", "QLD", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB", "SPY", "TQQQ"]
    trade_symbols = ["QLD", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'XLK', 'TLT', 'SHY', 'GLD', 'QLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 10, 'lookback': 63, 'q': 0.7, 'trend': 188, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
