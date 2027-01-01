"""Backlog idea #428360 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_lead_xlu_63_qld_shy; ix369465_correlation_regime; g_breadth_industries_200_50_upro_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428360
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_lead_xlu_63_qld_shy; ix369465_correlation_regime; g_breadth_industries_200_50_upro_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLU", "QLD", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLB", "TQQQ", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "UPRO"]
    trade_symbols = ["QLD", "SHY", "TQQQ", "UPRO"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XLU', 'QLD', 'SHY'], 'params': {'leader': 'XLU', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': True}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 21, 'lookback': 756, 'q': 0.99, 'trend': 150, 'freq': 'W'}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'UPRO', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}], 'risk_parity': True}
    overlays = []
