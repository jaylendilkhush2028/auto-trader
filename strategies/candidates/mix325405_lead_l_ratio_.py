"""Backlog idea #325405 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_lead_xly_20_tqqq_ief; g_ratio_xhb_spy_200_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325405
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_lead_xly_20_tqqq_ief; g_ratio_xhb_spy_200_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLY", "TQQQ", "IEF", "XHB", "SPY", "QLD"]
    trade_symbols = ["TQQQ", "IEF", "QLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XLY', 'TQQQ', 'IEF'], 'params': {'leader': 'XLY', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'QLD', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = []
