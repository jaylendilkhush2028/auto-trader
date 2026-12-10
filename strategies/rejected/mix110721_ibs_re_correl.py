"""Backlog idea #110721 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_21168; sp8_correlation_regime_90841.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 110721
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_21168; sp8_correlation_regime_90841."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "SPY", "SMH"]
    trade_symbols = ["TQQQ", "SMH"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'SPY', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'cash', 'n': 15, 'lookback': 176, 'q': 0.9, 'trend': 188, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH']}], 'risk_parity': True}
    overlays = []
