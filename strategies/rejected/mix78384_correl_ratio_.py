"""Backlog idea #78384 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_correlation_regime_29456; auto57465_ratio_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 78384
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_correlation_regime_29456; auto57465_ratio_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "TLT", "SPY", "GLD", "TQQQ"]
    trade_symbols = ["SSO", "TLT", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'TLT', 'n': 10, 'lookback': 126, 'q': 0.75, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SSO', 'TLT']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'GLD', 'TQQQ'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 62, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
