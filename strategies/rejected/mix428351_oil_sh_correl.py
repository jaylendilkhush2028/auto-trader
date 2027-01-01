"""Backlog idea #428351 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix367632_oil_shock_regime; ix367612_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428351
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix367632_oil_shock_regime; ix367612_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["USO", "QLD", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ"]
    trade_symbols = ["QLD", "GLD", "QQQ"]
    params = {'parts': [{'family': 'oil_shock_regime', 'symbols': ['USO', 'QLD', 'GLD'], 'params': {'oil': 'USO', 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 10, 'skip': 0, 'signal': 'ret', 'thr': 0.15, 'lookback': 630, 'scale': False, 'trend': 100, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 322, 'q': 0.7, 'trend': 150, 'freq': 'D'}, 'overlays': ['breakeven'], 'trade_symbols': ['QQQ']}], 'risk_parity': True}
    overlays = []
