"""Backlog idea #325402 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp18_trend_and_vol_214377; sp15_amihud_regime_178373; sp18_protective_aa_214295.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325402
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp18_trend_and_vol_214377; sp15_amihud_regime_178373; sp18_protective_aa_214295."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "SHY", "GLD", "IWM", "SMH", "TQQQ", "XLK", "XLY", "XLV", "IEF"]
    trade_symbols = ["SPY", "QQQ", "SHY", "GLD", "TQQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'SHY', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 126}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 42, 'lookback': 151, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 4}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SHY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['SHY'], 'top_k': 1, 'protection': 0, 'n': 158}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
