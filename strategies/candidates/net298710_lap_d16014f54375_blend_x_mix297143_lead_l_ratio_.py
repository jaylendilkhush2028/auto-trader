"""Backlog idea #298710 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_d16014f54375_blend and mix297143_lead_l_ratio_ | network link: their monthly returns correlate +0.28, estimated blend Sharpe 1.84.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 298710
    family = "blend"
    description = "Equal-risk blend of lap_d16014f54375_blend and mix297143_lead_l_ratio_ | network link: their monthly returns correlate +0.28, estimated blend Sharpe 1.84."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "SPY", "QQQ", "LQD", "IEF", "SHY", "QLD", "XRT", "XLP", "SSO"]
    trade_symbols = ["XLK", "TLT", "QQQ", "SPY", "SHY", "SSO", "IEF"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'IEF', 'SHY', 'QLD', 'SPY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['SPY'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SPY', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XRT', 'XLP', 'SSO', 'IEF'], 'params': {'num': 'XRT', 'den': 'XLP', 'n': 50, 'risk_on': ['SSO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': True}
    overlays = []
