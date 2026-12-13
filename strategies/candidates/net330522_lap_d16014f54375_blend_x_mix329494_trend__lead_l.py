"""Backlog idea #330522 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_d16014f54375_blend and mix329494_trend__lead_l | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.87.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 330522
    family = "blend"
    description = "Equal-risk blend of lap_d16014f54375_blend and mix329494_trend__lead_l | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.87."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "SPY", "QQQ", "GLD", "LQD", "SSO", "SHY"]
    trade_symbols = ["XLK", "TLT", "QQQ", "SPY", "GLD", "SSO", "SHY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD'], 'params': {'on': 'SPY', 'trend': 200, 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['GLD'], 'long_n': 378}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'SSO', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['SSO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}], 'risk_parity': True}
    overlays = []
