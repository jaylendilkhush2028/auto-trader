"""Backlog idea #325338 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp18_trend_and_vol_214336; g_bscaled_style_200_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325338
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp18_trend_and_vol_214336; g_bscaled_style_200_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "GLD", "IWD", "IWF", "IWN", "IWO", "MDY", "TQQQ", "IEF"]
    trade_symbols = ["SPY", "QQQ", "GLD", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'trend': 400, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_filter', 'market_trend'], 'trade_symbols': None}, {'family': 'breadth_scaled', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'TQQQ', 'IEF'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'target': 'TQQQ', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
