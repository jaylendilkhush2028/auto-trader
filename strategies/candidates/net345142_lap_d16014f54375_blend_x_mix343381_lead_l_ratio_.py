"""Backlog idea #345142 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_d16014f54375_blend and mix343381_lead_l_ratio_ | network link: their monthly returns correlate +0.21, estimated blend Sharpe 1.97.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 345142
    family = "blend"
    description = "Equal-risk blend of lap_d16014f54375_blend and mix343381_lead_l_ratio_ | network link: their monthly returns correlate +0.21, estimated blend Sharpe 1.97."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "SPY", "QQQ", "HYG", "IEF", "GLD", "SSO", "IWM", "XLY"]
    trade_symbols = ["XLK", "TLT", "QQQ", "SSO", "IEF", "XLY", "GLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'TLT', 'SSO'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['IWM', 'SPY', 'QQQ', 'GLD', 'XLY'], 'params': {'num': 'IWM', 'den': 'SPY', 'n': 250, 'risk_on': ['XLY'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['XLY', 'GLD']}], 'risk_parity': True}
    overlays = []
