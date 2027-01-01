"""Backlog idea #430027 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_lead_hyg_20_tqqq_shy; g_breadth_style_200_50_qld_ief; ix372891_trend_and_vol; ix374660_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430027
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_lead_hyg_20_tqqq_shy; g_breadth_style_200_50_qld_ief; ix372891_trend_and_vol; ix374660_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "TQQQ", "SHY", "IWD", "IWF", "IWN", "IWO", "MDY", "SPY", "QLD", "IEF", "QQQ", "GLD", "SSO"]
    trade_symbols = ["TQQQ", "SHY", "QLD", "IEF", "SPY", "QQQ", "GLD", "SSO"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'SHY'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'QLD', 'IEF'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 38, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 315}, 'overlays': ['atr_size', 'market_trend'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['SSO'], 'params': {'entry': 0.144, 'exit': 0.7, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
