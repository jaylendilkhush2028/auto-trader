"""Backlog idea #81734 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_20153; sp2_anchor_52w_37887; auto53553_stock_bond_corr_regime | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 81734
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_20153; sp2_anchor_52w_37887; auto53553_stock_bond_corr_regime | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "IWM", "SMH", "XLK", "TLT", "TQQQ", "SPY"]
    trade_symbols = ["QLD", "SMH", "XLK", "TLT", "TQQQ"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'anchor_52w', 'symbols': ['IWM', 'SMH'], 'params': {'anchor': 'IWM', 'risk_on': 'SMH', 'risk_off': 'cash', 'window': 126, 'hist': 1260, 'beta': 0.5, 'mode': 'level', 'freq': 'W', 'thr': 0.96}, 'overlays': [], 'trade_symbols': ['SMH']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 5, 'trend': 180}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['crash_vol']
