"""Backlog idea #450632 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp10_ibs_reversion_115959; g_ratio_xrt_xlp_50_tqqq_shy; g_breadth_industries_200_50_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 450632
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp10_ibs_reversion_115959; g_ratio_xrt_xlp_50_tqqq_shy; g_breadth_industries_200_50_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XRT", "XLP", "SHY", "SMH", "XBI", "KRE", "XHB", "XME", "XOP", "IBB", "KBE", "ITB", "IEF"]
    trade_symbols = ["TQQQ", "SHY", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XRT', 'XLP', 'TQQQ', 'SHY'], 'params': {'num': 'XRT', 'den': 'XLP', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
