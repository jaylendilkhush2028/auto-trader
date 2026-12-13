"""Backlog idea #311174 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp17_stock_bond_corr_regime_201369; sp16_ibs_reversion_188374 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 311174
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp17_stock_bond_corr_regime_201369; sp16_ibs_reversion_188374 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "IEF", "QLD", "SPY", "TQQQ", "SMH"]
    trade_symbols = ["QQQ", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'QLD', 'SPY', 'TQQQ', 'SMH'], 'params': {'eq': 'TQQQ', 'bond': 'IEF', 'n': 6, 'trend': 300}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'IEF', 'TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['crash_vol']
