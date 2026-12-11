"""Backlog idea #234639 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_ratio_xly_xlp_200_upro_ief; g_lead_xlu_63_upro_ief; g_breadth_industries_200_50_sso_shy; sp11_dispersion_rotation_132246.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 234639
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_ratio_xly_xlp_200_upro_ief; g_lead_xlu_63_upro_ief; g_breadth_industries_200_50_sso_shy; sp11_dispersion_rotation_132246."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLY", "XLP", "UPRO", "IEF", "XLU", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SSO", "SHY", "XLK", "XLF", "XLE", "XLV", "XLI", "XLB", "SPY"]
    trade_symbols = ["UPRO", "IEF", "SSO", "SHY", "XLK", "XLF", "XLE", "XLV", "XLP", "XLI", "XLU", "XLB"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'UPRO', 'IEF'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 200, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'lead_lag', 'symbols': ['XLU', 'UPRO', 'IEF'], 'params': {'leader': 'XLU', 'n': 63, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': True}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SSO', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['SSO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'dispersion_rotation', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'GLD', 'disp_n': 21, 'lookback': 756, 'q': 0.6, 'mom_n': 403, 'skip': 0, 'top_k': 4, 'high_mode': 'index', 'rev_n': 1008, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLP', 'XLI', 'XLU', 'XLB']}], 'risk_parity': False}
    overlays = []
