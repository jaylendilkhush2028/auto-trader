"""Backlog idea #359292 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo262440_mix261002_lead_l_ratio_ and lap_d16014f54375_blend | network link: their monthly returns correlate +0.25, estimated blend Sharpe 2.00.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 359292
    family = "blend"
    description = "Equal-risk blend of evo262440_mix261002_lead_l_ratio_ and lap_d16014f54375_blend | network link: their monthly returns correlate +0.25, estimated blend Sharpe 2.00."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["LQD", "XLK", "IEF", "QQQ", "IWM", "SPY", "GLD", "TLT"]
    trade_symbols = ["QQQ", "IEF", "SPY", "GLD", "XLK", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'IEF', 'QQQ'], 'params': {'leader': 'LQD', 'n': 122, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['IWM', 'SPY', 'QQQ', 'GLD'], 'params': {'num': 'IWM', 'den': 'SPY', 'n': 125, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'GLD']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
