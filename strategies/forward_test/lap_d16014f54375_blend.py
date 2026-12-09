"""Backlog idea #29926 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: evo9604_evo9510_g_sbcorr_xlk_tlt_21_200; evo9545_g_ibs_qqq_0p1_0p8_10_0.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 29926
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: evo9604_evo9510_g_sbcorr_xlk_tlt_21_200; evo9545_g_ibs_qqq_0p1_0p8_10_0."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "SPY", "QQQ"]
    trade_symbols = ["XLK", "TLT", "QQQ"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
