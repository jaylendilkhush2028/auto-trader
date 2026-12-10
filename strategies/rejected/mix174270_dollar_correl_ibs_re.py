"""Backlog idea #174270 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp14_dollar_cycle_regime_169208; auto53678_correlation_regime; sp1_ibs_reversion_19284.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 174270
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp14_dollar_cycle_regime_169208; auto53678_correlation_regime; sp1_ibs_reversion_19284."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["UUP", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "GLD"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'TQQQ'], 'params': {'dollar': 'UUP', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 21, 'signal': 'ma', 'thr': 0.0, 'ma': 100, 'lookback': 252, 'scale': False, 'trend': 100, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 15, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
