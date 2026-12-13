"""Backlog idea #284570 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_d16014f54375_blend and sp15_amihud_regime_178220 | network link: their monthly returns correlate +0.24, estimated blend Sharpe 1.87.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 284570
    family = "blend"
    description = "Equal-risk blend of lap_d16014f54375_blend and sp15_amihud_regime_178220 | network link: their monthly returns correlate +0.24, estimated blend Sharpe 1.87."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "SPY", "QQQ", "GLD"]
    trade_symbols = ["XLK", "TLT", "QQQ", "SPY", "GLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['SPY', 'GLD'], 'params': {'gauge': 'SPY', 'risk_on': 'SPY', 'risk_off': 'GLD', 'n': 63, 'lookback': 252, 'q': 0.525, 'mode': 'avoid', 'trend': 200, 'freq': 'D'}, 'overlays': ['kelly'], 'trade_symbols': ['SPY', 'GLD']}], 'risk_parity': True}
    overlays = []
