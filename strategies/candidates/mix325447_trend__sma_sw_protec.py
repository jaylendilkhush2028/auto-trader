"""Backlog idea #325447 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp18_trend_and_vol_214248; sp18_sma_switch_213995; sp18_protective_aa_214236.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325447
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp18_trend_and_vol_214248; sp18_sma_switch_213995; sp18_protective_aa_214236."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "GLD", "SHY", "TQQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "TLT"]
    trade_symbols = ["SPY", "QQQ", "GLD", "SHY", "TQQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "TLT"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD', 'SHY'], 'params': {'on': 'SPY', 'trend': 100, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'SHY', 'SPY'], 'params': {'on': 'QQQ', 'n': 158, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'TLT', 'GLD', 'SHY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['SHY'], 'top_k': 3, 'protection': 2, 'n': 158}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
