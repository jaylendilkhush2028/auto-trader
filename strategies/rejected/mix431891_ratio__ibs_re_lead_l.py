"""Backlog idea #431891 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix376582_ratio_regime; ix378212_ibs_reversion; g_lead_xhb_20_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431891
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix376582_ratio_regime; ix378212_ibs_reversion; g_lead_xhb_20_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "QQQ", "TLT", "UPRO", "TQQQ", "XHB", "IEF"]
    trade_symbols = ["UPRO", "TLT", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'TLT', 'UPRO'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 168, 'risk_on': ['UPRO'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['XHB', 'TQQQ', 'IEF'], 'params': {'leader': 'XHB', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
