"""Backlog idea #325378 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp13_ibs_reversion_154269; sp18_protective_aa_214363.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325378
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp13_ibs_reversion_154269; sp18_protective_aa_214363."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "GLD", "SPY"]
    trade_symbols = ["TQQQ", "QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'GLD', 'SPY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['GLD'], 'top_k': 4, 'protection': 0, 'n': 70}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'GLD']}], 'risk_parity': True}
    overlays = []
