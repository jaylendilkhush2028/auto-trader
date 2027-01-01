"""Backlog idea #448795 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix371183_correlation_regime; g_cross_tqqq_50_150; ix387101_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 448795
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix371183_correlation_regime; g_cross_tqqq_50_150; ix387101_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 8, 'lookback': 252, 'q': 0.875, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'sma_cross', 'symbols': ['TQQQ'], 'params': {'fast': 50, 'slow': 150}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.64, 'max_hold': 10, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
