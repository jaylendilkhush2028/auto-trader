"""Backlog idea #38661 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_20810; sp1_correlation_regime_28298.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38661
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_20810; sp1_correlation_regime_28298."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TLT"]
    trade_symbols = ["QQQ", "XLK", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'max_hold': 6}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'TLT', 'n': 15, 'lookback': 756, 'q': 0.8, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK', 'TLT']}], 'risk_parity': True}
    overlays = []
