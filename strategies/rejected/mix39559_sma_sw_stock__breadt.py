"""Backlog idea #39559 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_lrs_qqq_150_qld_ief; sp2_stock_bond_corr_regime_32963; g_breadth_style_200_60_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39559
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_lrs_qqq_150_qld_ief; sp2_stock_bond_corr_regime_32963; g_breadth_style_200_60_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "QLD", "IEF", "TLT", "SPY", "SMH", "GLD", "IWD", "IWF", "IWN", "IWO", "MDY", "TQQQ"]
    trade_symbols = ["QLD", "IEF", "SMH", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'QLD', 'IEF'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SMH', 'GLD'], 'params': {'eq': 'SMH', 'bond': 'GLD', 'n': 21, 'trend': 150}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'breadth_regime', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'TQQQ', 'IEF'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'threshold': 0.6, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
