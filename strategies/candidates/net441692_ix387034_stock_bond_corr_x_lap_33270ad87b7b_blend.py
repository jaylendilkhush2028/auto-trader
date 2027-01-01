"""Backlog idea #441692 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of ix387034_stock_bond_corr_regime and lap_33270ad87b7b_blend | network link: their monthly returns correlate +0.29, estimated blend Sharpe 1.90.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 441692
    family = "blend"
    description = "Equal-risk blend of ix387034_stock_bond_corr_regime and lap_33270ad87b7b_blend | network link: their monthly returns correlate +0.29, estimated blend Sharpe 1.90."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QQQ", "TLT", "XLK", "SPY", "HYG", "IEF", "SMH"]
    trade_symbols = ["QQQ", "TLT", "XLK", "IEF", "SMH"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'XLK', 'SPY'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 12, 'trend': 188}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT', 'XLK']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.075, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
