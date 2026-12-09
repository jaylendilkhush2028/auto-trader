"""Backlog idea #38750 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_ibs_reversion_18789; sp1_correlation_regime_29258.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38750
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_ibs_reversion_18789; sp1_correlation_regime_29258."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SHY"]
    trade_symbols = ["QLD", "QQQ", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.2, 'exit': 0.84, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'SHY', 'n': 10, 'lookback': 504, 'q': 0.7, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
