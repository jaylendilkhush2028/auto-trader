"""Backlog idea #209766 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_d16014f54375_blend and mix208288_ratio__lead_l | network link: their monthly returns correlate +0.28, estimated blend Sharpe 1.96.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 209766
    family = "blend"
    description = "Equal-risk blend of lap_d16014f54375_blend and mix208288_ratio__lead_l | network link: their monthly returns correlate +0.28, estimated blend Sharpe 1.96."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "SPY", "QQQ", "IWM", "GLD", "TQQQ", "LQD", "SHY", "DIA"]
    trade_symbols = ["XLK", "TLT", "QQQ", "SPY", "GLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['IWM', 'SPY', 'QQQ', 'GLD', 'TQQQ'], 'params': {'num': 'IWM', 'den': 'SPY', 'n': 375, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'DIA', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 88, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
