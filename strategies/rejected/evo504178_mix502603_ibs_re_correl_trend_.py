"""Backlog idea #504178 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: auto490096_ibs_reversion; evo461062_ix429360_correlation_regime; sp24_trend_and_vol_494092 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 504178
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: auto490096_ibs_reversion; evo461062_ix429360_correlation_regime; sp24_trend_and_vol_494092 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "SPY", "GLD"]
    trade_symbols = ["TQQQ", "IEF", "SPY", "QQQ", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 7, 'trend': 0}, 'overlays': ['chandelier'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'trend': 200, 'n': 45, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 176}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['market_trend']
