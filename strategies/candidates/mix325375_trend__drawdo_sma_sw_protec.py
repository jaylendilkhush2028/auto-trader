"""Backlog idea #325375 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp18_trend_and_vol_214264; g_ddc_tqqq_10_20; sp18_sma_switch_214008; sp18_protective_aa_214127.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325375
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp18_trend_and_vol_214264; g_ddc_tqqq_10_20; sp18_sma_switch_214008; sp18_protective_aa_214127."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "XLK", "GLD", "XLY", "TQQQ", "QQQ", "IEF", "SHY", "TLT", "SMH", "XLV", "IWM"]
    trade_symbols = ["SPY", "XLK", "GLD", "XLY", "TQQQ", "TLT", "QQQ", "SMH", "XLV", "IWM", "IEF", "SHY"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD', 'XLY'], 'params': {'on': 'SPY', 'trend': 150, 'n': 16, 'risk_on': ['XLY'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': None}, {'family': 'drawdown_control', 'symbols': ['TQQQ'], 'params': {'max_dd': 0.1, 'reentry': 20}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['QQQ', 'SPY', 'IEF', 'XLK', 'SHY', 'TLT'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['XLK'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SHY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['SHY'], 'top_k': 4, 'protection': 2, 'n': 132}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
