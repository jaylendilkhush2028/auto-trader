"""Backlog idea #378751 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp17_breadth_regime_201161; sp16_ibs_reversion_188374; sp17_stock_bond_corr_regime_201403 | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 378751
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp17_breadth_regime_201161; sp16_ibs_reversion_188374; sp17_stock_bond_corr_regime_201403 | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "TQQQ", "SHY", "QLD", "XLK"]
    trade_symbols = ["QLD", "SHY", "TQQQ", "XLK", "TLT", "IEF"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ', 'SHY', 'QLD'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.75, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': ['time_exit'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'IEF', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 8, 'trend': 150}, 'overlays': [], 'trade_symbols': ['XLK', 'TLT', 'IEF']}], 'risk_parity': False}
    overlays = ['crash_vol', 'market_trend']
