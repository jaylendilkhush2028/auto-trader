"""Backlog idea #325441 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_lead_xly_63_qld_shy; sp18_trend_and_vol_214257; g_breadth_style_200_60_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325441
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_lead_xly_63_qld_shy; sp18_trend_and_vol_214257; g_breadth_style_200_60_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLY", "QLD", "SHY", "QQQ", "GLD", "IEF", "IWD", "IWF", "IWN", "IWO", "MDY", "SPY"]
    trade_symbols = ["QLD", "SHY", "QQQ", "GLD", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XLY', 'QLD', 'SHY'], 'params': {'leader': 'XLY', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'trend_and_vol', 'symbols': ['QQQ', 'GLD', 'IEF'], 'params': {'on': 'QQQ', 'trend': 200, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 202}, 'overlays': ['atr_size'], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'QLD', 'IEF'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'threshold': 0.6, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = []
