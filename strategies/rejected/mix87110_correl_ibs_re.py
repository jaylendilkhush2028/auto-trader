"""Backlog idea #87110 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto53531_correlation_regime; sp1_ibs_reversion_21284.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 87110
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto53531_correlation_regime; sp1_ibs_reversion_21284."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "GLD", "TLT"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'GLD', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 10, 'lookback': 252, 'q': 0.85, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'exit': 0.96}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
