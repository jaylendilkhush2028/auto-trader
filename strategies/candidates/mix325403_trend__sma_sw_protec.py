"""Backlog idea #325403 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp18_trend_and_vol_214211; sp18_sma_switch_213844; sp18_protective_aa_214363.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325403
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp18_trend_and_vol_214211; sp18_sma_switch_213844; sp18_protective_aa_214363."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "GLD", "QQQ", "QLD", "TQQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF"]
    trade_symbols = ["SPY", "GLD", "QQQ", "TQQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD', 'QQQ'], 'params': {'on': 'SPY', 'trend': 105, 'n': 25, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 315}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['QQQ', 'QLD', 'GLD', 'SPY', 'TQQQ'], 'params': {'on': 'QQQ', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_size', 'market_trend'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'GLD', 'SPY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['GLD'], 'top_k': 4, 'protection': 0, 'n': 70}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'GLD']}], 'risk_parity': False}
    overlays = []
