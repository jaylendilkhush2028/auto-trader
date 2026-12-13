"""Backlog idea #245179 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_d16014f54375_blend and sp12_trend_and_vol_144461 | network link: their monthly returns correlate +0.25, estimated blend Sharpe 1.92.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 245179
    family = "blend"
    description = "Equal-risk blend of lap_d16014f54375_blend and sp12_trend_and_vol_144461 | network link: their monthly returns correlate +0.25, estimated blend Sharpe 1.92."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "SPY", "QQQ", "GLD"]
    trade_symbols = ["XLK", "TLT", "QQQ", "SPY", "GLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'trend': 98, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 126}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
