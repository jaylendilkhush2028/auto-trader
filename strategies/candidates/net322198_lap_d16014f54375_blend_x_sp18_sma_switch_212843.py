"""Backlog idea #322198 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_d16014f54375_blend and sp18_sma_switch_212843 | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.87.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 322198
    family = "blend"
    description = "Equal-risk blend of lap_d16014f54375_blend and sp18_sma_switch_212843 | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.87."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "SPY", "QQQ", "GLD"]
    trade_symbols = ["XLK", "TLT", "QQQ", "GLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'n': 200, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['market_trend', 'vol_target'], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
