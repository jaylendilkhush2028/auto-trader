"""Backlog idea #13405 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: evo9801_evo9564_g_sbcorr_xlk_tlt_21_100; g_lead_hyg_40_spy_tlt; g_ibs_xlk_0p2_0p7_5_0.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 13405
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: evo9801_evo9564_g_sbcorr_xlk_tlt_21_100; g_lead_hyg_40_spy_tlt; g_ibs_xlk_0p2_0p7_5_0."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "HYG", "SPY"]
    trade_symbols = ["XLK", "TLT", "SPY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 150}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'SPY', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.2, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
