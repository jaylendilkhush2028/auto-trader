"""Backlog idea #429997 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_breadth_industries_200_50_tqqq_shy; g_lead_hyg_20_upro_shy; ix372906_stock_bond_corr_regime; g_ratio_xrt_xlp_50_upro_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 429997
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_breadth_industries_200_50_tqqq_shy; g_lead_hyg_20_upro_shy; ix372906_stock_bond_corr_regime; g_ratio_xrt_xlp_50_upro_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "TQQQ", "SHY", "HYG", "UPRO", "XLK", "TLT", "GLD", "XLP"]
    trade_symbols = ["TQQQ", "SHY", "UPRO", "XLK", "TLT", "GLD"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'UPRO', 'SHY'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'GLD'], 'params': {'eq': 'XLK', 'bond': 'GLD', 'n': 6, 'trend': 225}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XRT', 'XLP', 'UPRO', 'SHY'], 'params': {'num': 'XRT', 'den': 'XLP', 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}], 'risk_parity': True}
    overlays = []
