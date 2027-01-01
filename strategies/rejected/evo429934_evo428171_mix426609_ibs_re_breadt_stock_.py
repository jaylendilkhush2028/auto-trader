"""Backlog idea #429934 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp10_ibs_reversion_115959; g_breadth_industries_200_50_qld_ief; ix362340_stock_bond_corr_regime | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 429934
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp10_ibs_reversion_115959; g_breadth_industries_200_50_qld_ief; ix362340_stock_bond_corr_regime | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "QLD", "IEF", "QQQ", "TLT", "SPY", "SHY", "GLD"]
    trade_symbols = ["TQQQ", "QLD", "IEF", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'QLD', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'IEF', 'QLD', 'SHY', 'GLD'], 'params': {'eq': 'QLD', 'bond': 'GLD', 'n': 8, 'trend': 224}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': False}
    overlays = ['crash_vol', 'market_trend']
