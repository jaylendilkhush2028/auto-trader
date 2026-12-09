"""Backlog idea #85305 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of ix84757_ratio_regime and lap_d0b184431303_blend | network link: their monthly returns correlate +0.21, estimated blend Sharpe 1.87.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 85305
    family = "blend"
    description = "Equal-risk blend of ix84757_ratio_regime and lap_d0b184431303_blend | network link: their monthly returns correlate +0.21, estimated blend Sharpe 1.87."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLI", "XLU", "SPY", "GLD", "XLK", "TLT", "HYG"]
    trade_symbols = ["SPY", "GLD", "XLK", "TLT"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'GLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 125, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': ['SPY', 'GLD']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 150}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'SPY', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.2, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
