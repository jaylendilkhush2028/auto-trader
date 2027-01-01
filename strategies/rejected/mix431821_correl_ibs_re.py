"""Backlog idea #431821 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix374665_correlation_regime; ix371102_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431821
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix374665_correlation_regime; ix371102_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SHY", "GLD", "IEF", "TQQQ", "TLT", "UPRO"]
    trade_symbols = ["TQQQ", "TLT", "UPRO"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'GLD', 'IEF', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 10, 'lookback': 403, 'q': 0.85, 'trend': 100, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.14, 'exit': 0.64, 'max_hold': 18, 'trend': 0}, 'overlays': ['breakeven'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
