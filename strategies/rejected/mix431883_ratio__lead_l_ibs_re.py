"""Backlog idea #431883 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_ratio_xhb_spy_200_qld_ief; ix372900_lead_lag; ix378190_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431883
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_ratio_xhb_spy_200_qld_ief; ix372900_lead_lag; ix378190_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XHB", "SPY", "QLD", "IEF", "LQD", "QQQ", "SHY", "DIA", "TQQQ", "TLT"]
    trade_symbols = ["QLD", "IEF", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'QLD', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'IEF', 'SHY', 'DIA', 'TQQQ', 'TLT'], 'params': {'leader': 'LQD', 'n': 202, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 3, 'trend': 0}, 'overlays': ['atr_filter'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
