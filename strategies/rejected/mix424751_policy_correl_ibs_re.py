"""Backlog idea #424751 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix360514_policy_stance_regime; ix358675_correlation_regime; sp10_ibs_reversion_115959.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 424751
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix360514_policy_stance_regime; ix358675_correlation_regime; sp10_ibs_reversion_115959."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SHY", "BIL", "QLD", "XLP", "XLK", "XLF", "XLE", "XLV", "XLY", "XLI", "XLU", "XLB", "TQQQ", "GLD"]
    trade_symbols = ["QLD", "XLP", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'policy_stance_regime', 'symbols': ['SHY', 'BIL', 'QLD', 'XLP'], 'params': {'gauge': 'front', 'risk_on': 'QLD', 'risk_off': 'XLP', 'n': 403, 'signal': 'ret', 'thr': 0.002, 'lookback': 756, 'scale': False, 'trend': 100, 'freq': 'M'}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'XLP']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 6, 'lookback': 126, 'q': 0.85, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
