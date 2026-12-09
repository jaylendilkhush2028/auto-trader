"""Backlog idea #53281 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_ratio_eem_spy_50_tqqq_shy; sp2_stock_bond_corr_regime_33298.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53281
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_ratio_eem_spy_50_tqqq_shy; sp2_stock_bond_corr_regime_33298."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["EEM", "SPY", "TQQQ", "SHY", "XLK", "TLT", "QLD"]
    trade_symbols = ["TQQQ", "SHY", "QLD", "TLT"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'TQQQ', 'SHY'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'TLT', 'n': 12, 'trend': 188}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'TLT']}], 'risk_parity': False}
    overlays = []
