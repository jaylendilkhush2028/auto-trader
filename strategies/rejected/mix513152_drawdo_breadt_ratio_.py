"""Backlog idea #513152 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_ddc_tqqq_15_20; g_breadth_style_200_50_qld_ief; g_ratio_xhb_spy_50_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 513152
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_ddc_tqqq_15_20; g_breadth_style_200_50_qld_ief; g_ratio_xhb_spy_50_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "IWD", "IWF", "IWN", "IWO", "MDY", "SPY", "QLD", "IEF", "XHB"]
    trade_symbols = ["TQQQ", "QLD", "IEF"]
    params = {'parts': [{'family': 'drawdown_control', 'symbols': ['TQQQ'], 'params': {'max_dd': 0.15, 'reentry': 20}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'QLD', 'IEF'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'QLD', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = []
