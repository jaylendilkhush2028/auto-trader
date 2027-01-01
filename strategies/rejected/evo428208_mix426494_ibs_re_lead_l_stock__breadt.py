"""Backlog idea #428208 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp13_ibs_reversion_154269; ix362330_lead_lag; ix364104_stock_bond_corr_regime; g_breadth_industries_200_50_upro_ief | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428208
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp13_ibs_reversion_154269; ix362330_lead_lag; ix364104_stock_bond_corr_regime; g_breadth_industries_200_50_upro_ief | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XME", "UPRO", "SHY", "SPY", "IEF", "SMH", "XBI", "KRE", "XHB", "XRT", "XOP", "IBB", "KBE", "ITB"]
    trade_symbols = ["TQQQ", "UPRO", "SHY", "SPY", "IEF", "SMH"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['XME', 'UPRO', 'SHY'], 'params': {'leader': 'XME', 'n': 12, 'risk_on': ['UPRO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF', 'SMH', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'IEF', 'trend': 210, 'n': 47}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'UPRO', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': True}
    overlays = ['market_trend']
