"""Backlog idea #428147 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of ix364036_trend_and_vol and lap_d16014f54375_blend | network link: their monthly returns correlate +0.20, estimated blend Sharpe 1.94 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428147
    family = "blend"
    description = "Equal-risk blend of ix364036_trend_and_vol and lap_d16014f54375_blend | network link: their monthly returns correlate +0.20, estimated blend Sharpe 1.94 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SPY", "QQQ", "GLD", "XLK", "TLT"]
    trade_symbols = ["SPY", "QQQ", "GLD", "XLK", "TLT"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 126}, 'overlays': ['atr_size', 'vol_target', 'crash_vol'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['market_trend']
