"""Backlog idea #172606 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp5_correlation_regime_50134; sp9_sma_switch_103539; sp7_ibs_reversion_70696.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 172606
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp5_correlation_regime_50134; sp9_sma_switch_103539; sp7_ibs_reversion_70696."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "TQQQ", "GLD", "QQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 10, 'lookback': 63, 'q': 0.7, 'trend': 188, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'GLD', 'SPY', 'TQQQ'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.25, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
