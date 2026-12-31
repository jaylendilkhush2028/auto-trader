"""Backlog idea #361070 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo268721_sp14_stock_bond_corr_regime_166704 and lap_33270ad87b7b_blend | network link: their monthly returns correlate +0.28, estimated blend Sharpe 1.91.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 361070
    family = "blend"
    description = "Equal-risk blend of evo268721_sp14_stock_bond_corr_regime_166704 and lap_33270ad87b7b_blend | network link: their monthly returns correlate +0.28, estimated blend Sharpe 1.91."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QQQ", "TLT", "SPY", "SMH", "HYG", "IEF"]
    trade_symbols = ["QQQ", "TLT", "IEF", "SMH"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SMH'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 10, 'trend': 188}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.075, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
