"""Backlog idea #45737 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_correlation_regime_28640; sp3_seasonal_switch_42818.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45737
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_correlation_regime_28640; sp3_seasonal_switch_42818."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "TLT", "QQQ", "IEF", "SPY", "GLD"]
    trade_symbols = ["TQQQ", "TLT", "QQQ", "XLK"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 15, 'lookback': 504, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'seasonal_switch', 'symbols': ['QQQ', 'XLK', 'IEF', 'SPY', 'GLD', 'TLT'], 'params': {'risky': ['QQQ', 'XLK'], 'safe': ['TLT'], 'months': [10, 11, 12, 1, 2, 3, 4, 5, 6, 7]}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'XLK', 'TLT']}], 'risk_parity': False}
    overlays = []
