"""Backlog idea #325465 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp13_ibs_reversion_154269; sp18_trend_and_vol_214377; sp18_sma_switch_213934.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325465
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp13_ibs_reversion_154269; sp18_trend_and_vol_214377; sp18_sma_switch_213934."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "QQQ", "SHY", "GLD", "IEF", "XLK"]
    trade_symbols = ["TQQQ", "SPY", "QQQ", "SHY", "GLD", "XLK", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'SHY', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 126}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['QQQ', 'SPY', 'IEF', 'XLK', 'SHY'], 'params': {'on': 'QQQ', 'n': 188, 'risk_on': ['XLK'], 'risk_off': ['IEF']}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'IEF']}], 'risk_parity': True}
    overlays = []
