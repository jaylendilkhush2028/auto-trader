"""Backlog idea #502530 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_d16014f54375_blend and sp24_trend_and_vol_494504 | network link: their monthly returns correlate +0.10, estimated blend Sharpe 1.96.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 502530
    family = "blend"
    description = "Equal-risk blend of lap_d16014f54375_blend and sp24_trend_and_vol_494504 | network link: their monthly returns correlate +0.10, estimated blend Sharpe 1.96."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "SPY", "QQQ", "SHY", "GLD", "TQQQ"]
    trade_symbols = ["XLK", "TLT", "QQQ", "SPY", "SHY", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'SHY', 'GLD', 'TQQQ'], 'params': {'on': 'SPY', 'trend': 100, 'n': 32, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'long_n': 198}, 'overlays': ['crash_vol', 'atr_size', 'market_trend', 'vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
