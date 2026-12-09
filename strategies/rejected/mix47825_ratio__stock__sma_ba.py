"""Backlog idea #47825 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_ratio_xli_xlu_50_upro_shy; sp2_stock_bond_corr_regime_32941; g_band_tqqq_200_0p01.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47825
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_ratio_xli_xlu_50_upro_shy; sp2_stock_bond_corr_regime_32941; g_band_tqqq_200_0p01."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "UPRO", "SHY", "QQQ", "TLT", "SPY", "TQQQ"]
    trade_symbols = ["UPRO", "SHY", "QQQ", "TLT", "TQQQ"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'UPRO', 'SHY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'UPRO', 'SPY'], 'params': {'eq': 'UPRO', 'bond': 'TLT', 'n': 20}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT', 'UPRO']}, {'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.01}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
