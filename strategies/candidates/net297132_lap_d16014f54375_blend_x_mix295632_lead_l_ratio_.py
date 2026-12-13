"""Backlog idea #297132 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_d16014f54375_blend and mix295632_lead_l_ratio_ | network link: their monthly returns correlate +0.28, estimated blend Sharpe 1.95.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 297132
    family = "blend"
    description = "Equal-risk blend of lap_d16014f54375_blend and mix295632_lead_l_ratio_ | network link: their monthly returns correlate +0.28, estimated blend Sharpe 1.95."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "SPY", "QQQ", "LQD", "SHY", "IEF", "IWM", "GLD"]
    trade_symbols = ["XLK", "TLT", "QQQ", "SPY", "IEF", "GLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'IEF', 'SPY'], 'params': {'leader': 'LQD', 'n': 94, 'risk_on': ['SPY'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['IWM', 'SPY', 'QQQ', 'GLD', 'TLT'], 'params': {'num': 'IWM', 'den': 'SPY', 'n': 312, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
