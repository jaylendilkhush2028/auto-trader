"""Backlog idea #75003 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto53372_ibs_reversion; sp2_stock_bond_corr_regime_33806; g_lrs_spy_200_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 75003
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto53372_ibs_reversion; sp2_stock_bond_corr_regime_33806; g_lrs_spy_200_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "TLT", "SPY", "IEF"]
    trade_symbols = ["TQQQ", "XLK", "TLT", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 7, 'trend': 0}, 'overlays': ['kelly'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 4, 'trend': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['SPY', 'TQQQ', 'IEF'], 'params': {'on': 'SPY', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
