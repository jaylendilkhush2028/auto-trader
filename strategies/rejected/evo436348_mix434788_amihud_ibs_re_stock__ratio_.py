"""Backlog idea #436348 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix372845_amihud_regime; sp10_ibs_reversion_115959; sp23_stock_bond_corr_regime_431779; g_ratio_xhb_spy_200_upro_ief | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 436348
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix372845_amihud_regime; sp10_ibs_reversion_115959; sp23_stock_bond_corr_regime_431779; g_ratio_xhb_spy_200_upro_ief | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "GLD", "IEF", "TQQQ", "QQQ", "TLT", "UPRO", "XHB", "SPY"]
    trade_symbols = ["SMH", "IEF", "TQQQ", "QQQ", "TLT", "UPRO"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'IEF'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 29, 'lookback': 151, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 8}, 'overlays': ['crash_vol', 'scale_out'], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'UPRO'], 'params': {'eq': 'UPRO', 'bond': 'TLT', 'n': 10, 'trend': 180}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'UPRO', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': False}
    overlays = ['crash_vol']
