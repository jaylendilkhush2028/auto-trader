"""Backlog idea #408823 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of ix117195_wf_model and lap_d0b184431303_blend | network link: their monthly returns correlate -0.35, estimated blend Sharpe 2.03.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 408823
    family = "blend"
    description = "Equal-risk blend of ix117195_wf_model and lap_d0b184431303_blend | network link: their monthly returns correlate -0.35, estimated blend Sharpe 2.03."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QQQ", "SPY", "XLK", "TLT", "HYG"]
    trade_symbols = ["QQQ", "XLK", "TLT", "SPY"]
    params = {'parts': [{'family': 'wf_model', 'symbols': ['QQQ', 'SPY'], 'params': {'model': 'lda', 'thr': 0.825}, 'overlays': ['crash_vol', 'breakeven'], 'trade_symbols': ['QQQ']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 150}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'SPY', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.2, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
