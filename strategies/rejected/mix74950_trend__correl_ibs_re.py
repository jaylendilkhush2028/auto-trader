"""Backlog idea #74950 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp6_trend_and_vol_65177; ix38970_correlation_regime; ix54705_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 74950
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp6_trend_and_vol_65177; ix38970_correlation_regime; ix54705_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "QLD"]
    trade_symbols = ["SPY", "QQQ", "GLD", "XLK", "UPRO", "QLD"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD', 'XLK'], 'params': {'on': 'SPY', 'trend': 300, 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'long_n': 403}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 10, 'lookback': 756, 'q': 0.8, 'trend': 150, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.14, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
