"""Backlog idea #325424 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp18_trend_and_vol_214157; sp14_correlation_regime_167538.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325424
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp18_trend_and_vol_214157; sp14_correlation_regime_167538."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "GLD", "DIA", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "IEF", "UPRO", "SMH"]
    trade_symbols = ["SPY", "GLD", "DIA", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD', 'DIA'], 'params': {'on': 'SPY', 'trend': 100, 'n': 30, 'risk_on': ['DIA'], 'risk_off': ['GLD'], 'long_n': 151}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF', 'UPRO', 'SPY', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 529, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
