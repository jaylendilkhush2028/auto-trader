"""Backlog idea #438228 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_lead_lqd_63_qld_ief; g_breadth_industries_200_50_upro_ief; ix374788_inflation_surge_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 438228
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_lead_lqd_63_qld_ief; g_breadth_industries_200_50_upro_ief; ix374788_inflation_surge_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QLD", "IEF", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "UPRO", "TIP", "DBC", "XLB"]
    trade_symbols = ["QLD", "IEF", "UPRO", "XLB"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'UPRO', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'inflation_surge_regime', 'symbols': ['TIP', 'IEF', 'DBC', 'QLD', 'XLB'], 'params': {'gauge': 'both', 'growth': 'QLD', 'hedge': 'XLB', 'n': 252, 'signal': 'ret', 'thr': 0.04, 'lookback': 504, 'trend': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['QLD', 'XLB']}], 'risk_parity': False}
    overlays = []
