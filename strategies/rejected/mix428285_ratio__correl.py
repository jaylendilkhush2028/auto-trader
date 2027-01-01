"""Backlog idea #428285 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix369412_ratio_regime; ix369476_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428285
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix369412_ratio_regime; ix369476_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "XLK", "SHY", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB", "SPY", "IEF", "QQQ"]
    trade_symbols = ["XLK", "SHY", "QQQ"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'XLK', 'SHY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 160, 'risk_on': ['XLK'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['XLK', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'SHY', 'QQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'SHY', 'n': 19, 'lookback': 252, 'q': 0.75, 'trend': 125, 'freq': 'D'}, 'overlays': ['breakeven'], 'trade_symbols': ['QQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
