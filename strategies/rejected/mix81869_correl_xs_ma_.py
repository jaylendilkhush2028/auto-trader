"""Backlog idea #81869 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto53678_correlation_regime; ix81292_xs_ma_distance.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 81869
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto53678_correlation_regime; ix81292_xs_ma_distance."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "GLD", "TQQQ", "QQQ", "SMH", "IWM"]
    trade_symbols = ["TQQQ", "SHY", "QQQ", "XLK", "SMH", "XLY", "XLV", "IWM"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 15, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'xs_ma_distance', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'params': {'short': 16, 'long': 200, 'top_k': 1, 'freq': 'M'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
