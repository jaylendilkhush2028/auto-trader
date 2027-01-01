"""Backlog idea #430111 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_ratio_xhb_spy_200_tqqq_ief; ix372960_stock_bond_corr_regime; ix372974_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430111
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_ratio_xhb_spy_200_tqqq_ief; ix372960_stock_bond_corr_regime; ix372974_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XHB", "SPY", "TQQQ", "IEF", "XLK", "TLT", "SHY", "SMH"]
    trade_symbols = ["TQQQ", "IEF", "XLK", "TLT", "SHY", "SMH"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'TQQQ', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'IEF', 'SHY'], 'params': {'eq': 'XLK', 'bond': 'SHY', 'n': 8, 'trend': 120}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.15, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
