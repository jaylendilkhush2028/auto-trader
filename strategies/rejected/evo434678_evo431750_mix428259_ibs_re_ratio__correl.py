"""Backlog idea #434678 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp19_ibs_reversion_221085; g_ratio_xhb_spy_200_tqqq_ief; sp14_correlation_regime_166978; ix367736_stock_bond_corr_regime | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434678
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp19_ibs_reversion_221085; g_ratio_xhb_spy_200_tqqq_ief; sp14_correlation_regime_166978; ix367736_stock_bond_corr_regime | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XHB", "SPY", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "QQQ", "TLT", "SSO", "GLD", "SMH"]
    trade_symbols = ["TQQQ", "IEF", "SMH"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'TQQQ', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 202, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'GLD', 'SMH', 'IEF'], 'params': {'eq': 'SMH', 'bond': 'IEF', 'n': 13, 'trend': 250}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'IEF']}], 'risk_parity': False}
    overlays = ['crash_vol', 'market_trend']
