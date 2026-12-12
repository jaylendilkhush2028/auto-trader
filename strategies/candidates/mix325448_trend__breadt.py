"""Backlog idea #325448 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp18_trend_and_vol_214319; g_bscaled_style_200_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325448
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp18_trend_and_vol_214319; g_bscaled_style_200_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "GLD", "QQQ", "IWD", "IWF", "IWN", "IWO", "MDY", "TQQQ", "SHY"]
    trade_symbols = ["SPY", "GLD", "QQQ", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD', 'QQQ'], 'params': {'on': 'SPY', 'trend': 100, 'n': 25, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 202}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': None}, {'family': 'breadth_scaled', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'TQQQ', 'SHY'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'target': 'TQQQ', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
