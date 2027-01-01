"""Backlog idea #430063 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix371106_lead_lag; g_ratio_smh_spy_200_tqqq_shy; g_breadth_style_200_50_upro_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430063
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix371106_lead_lag; g_ratio_smh_spy_200_tqqq_shy; g_breadth_style_200_50_upro_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "XLK", "GLD", "SMH", "TQQQ", "IWD", "IWF", "IWN", "IWO", "MDY", "UPRO", "IEF"]
    trade_symbols = ["XLK", "GLD", "TQQQ", "SHY", "UPRO", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'XLK', 'GLD'], 'params': {'leader': 'HYG', 'n': 56, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['XLK', 'GLD']}, {'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'TQQQ', 'SHY'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'UPRO', 'IEF'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'threshold': 0.5, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': True}
    overlays = []
