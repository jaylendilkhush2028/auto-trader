"""Backlog idea #428354 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp14_correlation_regime_167538; ix369412_ratio_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428354
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp14_correlation_regime_167538; ix369412_ratio_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "IEF", "UPRO", "SPY", "SMH", "SHY"]
    trade_symbols = ["TQQQ", "IEF", "XLK", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF', 'UPRO', 'SPY', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 529, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'XLK', 'SHY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 160, 'risk_on': ['XLK'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['XLK', 'SHY']}], 'risk_parity': True}
    overlays = []
