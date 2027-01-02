"""Backlog idea #513149 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_lead_dbc_20_qld_ief; g_breadth_industries_200_50_sso_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 513149
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_lead_dbc_20_qld_ief; g_breadth_industries_200_50_sso_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DBC", "QLD", "IEF", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SSO", "SHY"]
    trade_symbols = ["QLD", "IEF", "SSO", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['DBC', 'QLD', 'IEF'], 'params': {'leader': 'DBC', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': True}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SSO', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['SSO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}], 'risk_parity': False}
    overlays = []
