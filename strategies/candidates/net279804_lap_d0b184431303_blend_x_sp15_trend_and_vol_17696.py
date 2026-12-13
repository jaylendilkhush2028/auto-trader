"""Backlog idea #279804 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_d0b184431303_blend and sp15_trend_and_vol_176967 | network link: their monthly returns correlate +0.29, estimated blend Sharpe 1.85.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 279804
    family = "blend"
    description = "Equal-risk blend of lap_d0b184431303_blend and sp15_trend_and_vol_176967 | network link: their monthly returns correlate +0.29, estimated blend Sharpe 1.85."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "HYG", "SPY", "QQQ", "GLD", "TQQQ", "QLD"]
    trade_symbols = ["XLK", "TLT", "SPY", "QQQ", "GLD", "TQQQ", "QLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 150}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'SPY', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.2, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD', 'TQQQ', 'QLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
