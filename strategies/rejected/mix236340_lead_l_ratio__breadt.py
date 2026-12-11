"""Backlog idea #236340 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_lead_dbc_63_tqqq_shy; g_ratio_xhb_spy_200_qld_shy; g_breadth_industries_200_60_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 236340
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_lead_dbc_63_tqqq_shy; g_ratio_xhb_spy_200_qld_shy; g_breadth_industries_200_60_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DBC", "TQQQ", "SHY", "XHB", "SPY", "QLD", "SMH", "XBI", "KRE", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "IEF"]
    trade_symbols = ["TQQQ", "SHY", "QLD", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['DBC', 'TQQQ', 'SHY'], 'params': {'leader': 'DBC', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': True}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'QLD', 'SHY'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.6, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
