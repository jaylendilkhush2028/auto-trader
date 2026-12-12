"""Backlog idea #268823 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_breadth_industries_200_50_tqqq_ief; sp14_stock_bond_corr_regime_166843; sp10_ibs_reversion_115959.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 268823
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_breadth_industries_200_50_tqqq_ief; sp14_stock_bond_corr_regime_166843; sp10_ibs_reversion_115959."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "TQQQ", "IEF", "QQQ", "TLT", "SPY", "SSO", "UPRO"]
    trade_symbols = ["TQQQ", "IEF", "UPRO"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'IEF', 'UPRO'], 'params': {'eq': 'UPRO', 'bond': 'IEF', 'n': 20, 'trend': 225}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
