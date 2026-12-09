"""Backlog idea #38695 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_19624; sp1_correlation_regime_28830.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38695
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_19624; sp1_correlation_regime_28830."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "TLT"]
    trade_symbols = ["TQQQ", "SSO", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'TLT', 'n': 10, 'lookback': 126, 'q': 0.75, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SSO', 'TLT']}], 'risk_parity': True}
    overlays = []
