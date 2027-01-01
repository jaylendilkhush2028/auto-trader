"""Backlog idea #436465 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix371237_lead_lag; g_breadth_industries_200_50_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 436465
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix371237_lead_lag; g_breadth_industries_200_50_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "TLT", "SPY", "SHY", "IEF", "IWM", "UPRO", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "TQQQ"]
    trade_symbols = ["UPRO", "IEF", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'TLT', 'SPY', 'SHY', 'IEF', 'IWM', 'UPRO'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
