"""Backlog idea #43615 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_correlation_regime_28783; sp3_trend_and_vol_42106.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43615
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_correlation_regime_28783; sp3_trend_and_vol_42106."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "IEF", "SPY", "QQQ", "GLD", "UPRO"]
    trade_symbols = ["QLD", "IEF", "SPY", "QQQ", "GLD", "UPRO"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'IEF', 'n': 42, 'lookback': 126, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD', 'UPRO'], 'params': {'on': 'SPY', 'trend': 200, 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['GLD'], 'long_n': 176}, 'overlays': ['atr_filter'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
