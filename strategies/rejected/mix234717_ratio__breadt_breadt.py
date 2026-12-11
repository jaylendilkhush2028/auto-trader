"""Backlog idea #234717 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_ratio_xhb_spy_200_upro_shy; g_breadth_style_200_60_qld_ief; g_bscaled_style_200_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 234717
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_ratio_xhb_spy_200_upro_shy; g_breadth_style_200_60_qld_ief; g_bscaled_style_200_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XHB", "SPY", "UPRO", "SHY", "IWD", "IWF", "IWN", "IWO", "MDY", "QLD", "IEF", "TQQQ"]
    trade_symbols = ["UPRO", "SHY", "QLD", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'UPRO', 'SHY'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'QLD', 'IEF'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'threshold': 0.6, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'breadth_scaled', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'TQQQ', 'SHY'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'target': 'TQQQ', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
