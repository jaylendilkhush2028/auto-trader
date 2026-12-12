"""Backlog idea #325335 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_lead_lqd_20_qld_shy; sp18_sma_switch_213884; g_breadth_style_200_50_tqqq_shy; sp18_trend_and_vol_214162.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325335
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_lead_lqd_20_qld_shy; sp18_sma_switch_213884; g_breadth_style_200_50_tqqq_shy; sp18_trend_and_vol_214162."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QLD", "SHY", "SPY", "QQQ", "GLD", "IWD", "IWF", "IWN", "IWO", "MDY", "TQQQ"]
    trade_symbols = ["QLD", "SHY", "QQQ", "TQQQ", "SPY", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'sma_switch', 'symbols': ['SPY', 'QQQ', 'GLD', 'SHY'], 'params': {'on': 'SPY', 'n': 500, 'risk_on': ['QQQ'], 'risk_off': ['SHY']}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'TQQQ', 'SHY'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD', 'TQQQ'], 'params': {'on': 'SPY', 'trend': 100, 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'long_n': 504}, 'overlays': ['atr_size'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
