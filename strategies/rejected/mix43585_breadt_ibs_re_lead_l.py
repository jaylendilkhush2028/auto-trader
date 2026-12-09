"""Backlog idea #43585 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_breadth_style_200_60_qld_shy; sp1_ibs_reversion_20793; sp1_lead_lag_22720.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43585
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_breadth_style_200_60_qld_shy; sp1_ibs_reversion_20793; sp1_lead_lag_22720."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWD", "IWF", "IWN", "IWO", "MDY", "SPY", "QLD", "SHY", "UPRO", "XHB", "XLK", "TQQQ"]
    trade_symbols = ["QLD", "SHY", "UPRO", "TQQQ"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'QLD', 'SHY'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'threshold': 0.6, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'exit': 0.4, 'entry': 0.16}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['XHB', 'XLK', 'SHY', 'TQQQ'], 'params': {'leader': 'XHB', 'n': 202, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
