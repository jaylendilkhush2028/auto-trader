"""Backlog idea #325407 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp18_sma_switch_213967; sp18_trend_and_vol_214262; sp18_protective_aa_214346.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325407
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp18_sma_switch_213967; sp18_trend_and_vol_214262; sp18_protective_aa_214346."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "XLK", "GLD", "QQQ", "SHY", "XLY", "SMH", "XLV", "IWM", "IEF"]
    trade_symbols = ["QQQ", "GLD", "SPY", "SHY", "XLY", "XLK", "SMH", "XLV", "IWM", "IEF"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['SPY', 'XLK', 'GLD', 'QQQ'], 'params': {'on': 'SPY', 'n': 225, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'SHY', 'GLD', 'XLY'], 'params': {'on': 'SPY', 'risk_on': ['XLY'], 'risk_off': ['GLD'], 'trend': 300, 'n': 25}, 'overlays': [], 'trade_symbols': None}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SHY', 'SPY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['SHY'], 'top_k': 5, 'protection': 0, 'n': 158}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SHY']}], 'risk_parity': False}
    overlays = []
