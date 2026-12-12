"""Backlog idea #325464 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp10_ibs_reversion_115959; sp18_trend_and_vol_214211; sp14_correlation_regime_167538; sp18_ma_rule_213970.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325464
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp10_ibs_reversion_115959; sp18_trend_and_vol_214211; sp14_correlation_regime_167538; sp18_ma_rule_213970."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "GLD", "QQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "UPRO", "SMH", "QLD"]
    trade_symbols = ["TQQQ", "SPY", "GLD", "QQQ", "IEF", "QLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD', 'QQQ'], 'params': {'on': 'SPY', 'trend': 105, 'n': 25, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 315}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF', 'UPRO', 'SPY', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 529, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ma_rule', 'symbols': ['QLD'], 'params': {'kind': 'sma', 'mode': 'cross', 'fast': 50, 'slow': 200, 'n': 30, 'tol': 0.01}, 'overlays': ['atr_filter'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
