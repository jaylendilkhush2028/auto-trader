"""Backlog idea #325361 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp18_trend_and_vol_214411; g_breadth_style_200_50_qld_ief; g_lead_lqd_63_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325361
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp18_trend_and_vol_214411; g_breadth_style_200_50_qld_ief; g_lead_lqd_63_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "XLK", "GLD", "IEF", "IWD", "IWF", "IWN", "IWO", "MDY", "QLD", "LQD"]
    trade_symbols = ["SPY", "XLK", "GLD", "IEF", "QLD"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD', 'IEF'], 'params': {'on': 'SPY', 'trend': 100, 'n': 20, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'QLD', 'IEF'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = []
