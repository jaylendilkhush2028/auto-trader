"""Backlog idea #431849 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix376516_lead_lag; g_breadth_industries_200_50_upro_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431849
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix376516_lead_lag; g_breadth_industries_200_50_upro_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "TLT", "SHY", "SSO", "TQQQ", "GLD", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "UPRO", "IEF"]
    trade_symbols = ["TQQQ", "GLD", "UPRO", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'SSO', 'TQQQ', 'GLD'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['scale_out'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'UPRO', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': False}
    overlays = []
