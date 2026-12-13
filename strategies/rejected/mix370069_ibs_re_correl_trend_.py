"""Backlog idea #370069 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: evo232993_sp10_ibs_reversion_115959; sp17_correlation_regime_202509; sp21_trend_and_vol_306522.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 370069
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: evo232993_sp10_ibs_reversion_115959; sp17_correlation_regime_202509; sp21_trend_and_vol_306522."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "GLD", "TLT", "SPY", "DIA", "QLD"]
    trade_symbols = ["TQQQ", "GLD", "SPY", "QQQ", "DIA", "QLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.216, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'GLD', 'TLT', 'SPY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 4, 'lookback': 126, 'q': 0.6, 'trend': 70, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD', 'QQQ', 'DIA', 'QLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 25, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
