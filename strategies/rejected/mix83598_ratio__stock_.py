"""Backlog idea #83598 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: evo13437_g_ratio_xli_xlu_50_tqqq_ief; sp2_stock_bond_corr_regime_33221.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 83598
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: evo13437_g_ratio_xli_xlu_50_tqqq_ief; sp2_stock_bond_corr_regime_33221."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "TQQQ", "IEF", "SPY", "XLK", "TLT"]
    trade_symbols = ["TQQQ", "IEF", "XLK", "TLT"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'TQQQ', 'IEF', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 4, 'trend': 150}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
