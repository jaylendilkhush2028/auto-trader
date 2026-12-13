"""Backlog idea #292394 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_d16014f54375_blend and sp16_ratio_regime_189139 | network link: their monthly returns correlate +0.14, estimated blend Sharpe 1.88.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 292394
    family = "blend"
    description = "Equal-risk blend of lap_d16014f54375_blend and sp16_ratio_regime_189139 | network link: their monthly returns correlate +0.14, estimated blend Sharpe 1.88."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "SPY", "QQQ", "IWM", "GLD"]
    trade_symbols = ["XLK", "TLT", "QQQ", "GLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['IWM', 'SPY', 'QQQ', 'GLD'], 'params': {'num': 'IWM', 'den': 'SPY', 'n': 468, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
