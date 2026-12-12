"""Backlog idea #294110 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp16_ratio_regime_189379; sp14_correlation_regime_166978.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 294110
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp16_ratio_regime_189379; sp14_correlation_regime_166978."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "QQQ", "SHY", "GLD", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB", "DIA"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'SHY', 'GLD', 'TQQQ'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 62, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 202, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}], 'risk_parity': False}
    overlays = []
