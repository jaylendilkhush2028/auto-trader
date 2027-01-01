"""Backlog idea #430084 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_lead_xlu_63_tqqq_ief; g_breadth_industries_200_50_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430084
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_lead_xlu_63_tqqq_ief; g_breadth_industries_200_50_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLU", "TQQQ", "IEF", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SHY"]
    trade_symbols = ["TQQQ", "IEF", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XLU', 'TQQQ', 'IEF'], 'params': {'leader': 'XLU', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': True}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
