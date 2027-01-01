"""Backlog idea #428356 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix371089_macro_momentum_regime; ix369488_stock_bond_corr_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428356
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix371089_macro_momentum_regime; ix369488_stock_bond_corr_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLY", "XLU", "XLP", "IEF", "HYG", "SMH", "QQQ", "QLD", "SPY", "TLT"]
    trade_symbols = ["SMH", "QQQ", "TLT", "QLD"]
    params = {'parts': [{'family': 'macro_momentum_regime', 'symbols': ['XLI', 'XLY', 'XLU', 'XLP', 'IEF', 'HYG', 'SMH'], 'params': {'gauges': ['growth', 'rates', 'credit'], 'risk_on': 'SMH', 'risk_off': 'cash', 'n': 315, 'thr': 0.6667, 'mode': 'switch', 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'QLD', 'SPY', 'TLT'], 'params': {'eq': 'QLD', 'bond': 'TLT', 'n': 6, 'trend': 168}, 'overlays': ['crash_vol', 'atr_filter'], 'trade_symbols': ['QQQ', 'TLT', 'QLD']}], 'risk_parity': True}
    overlays = []
