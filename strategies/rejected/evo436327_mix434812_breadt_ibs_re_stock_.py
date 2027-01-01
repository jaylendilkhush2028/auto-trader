"""Backlog idea #436327 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix376572_breadth_regime; sp10_ibs_reversion_115959; sp23_stock_bond_corr_regime_431680 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 436327
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix376572_breadth_regime; sp10_ibs_reversion_115959; sp23_stock_bond_corr_regime_431680 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "XLK", "QLD", "TQQQ", "SMH"]
    trade_symbols = ["QLD", "IEF", "TQQQ", "SMH", "TLT"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'XLK', 'QLD'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 125, 'threshold': 0.4, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': ['crash_vol', 'atr_filter'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SMH'], 'params': {'eq': 'SMH', 'bond': 'TLT', 'n': 21, 'trend': 150}, 'overlays': [], 'trade_symbols': ['SMH', 'TLT']}], 'risk_parity': False}
    overlays = ['crash_vol']
