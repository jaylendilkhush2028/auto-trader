"""Backlog idea #181602 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto57552_correlation_regime; sp1_ibs_reversion_19284; sp9_trend_and_vol_104757.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 181602
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto57552_correlation_regime; sp1_ibs_reversion_19284; sp9_trend_and_vol_104757."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "GLD", "SPY", "QQQ", "SHY"]
    trade_symbols = ["TQQQ", "GLD", "SPY", "QQQ", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 15, 'lookback': 529, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'SHY', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 504}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
