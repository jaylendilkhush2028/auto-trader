"""Backlog idea #440009 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix381818_trend_and_vol; sp23_correlation_regime_432032.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 440009
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix381818_trend_and_vol; sp23_correlation_regime_432032."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "XLK", "GLD", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "SSO", "TQQQ"]
    trade_symbols = ["SPY", "XLK", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD'], 'params': {'on': 'SPY', 'trend': 250, 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'long_n': 378}, 'overlays': ['atr_size', 'market_trend'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'SPY', 'SSO', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 252, 'q': 0.9, 'trend': 188, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}], 'risk_parity': False}
    overlays = []
