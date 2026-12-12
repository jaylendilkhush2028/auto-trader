"""Backlog idea #209767 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_d16014f54375_blend and sp10_lead_lag_118582 | network link: their monthly returns correlate +0.28, estimated blend Sharpe 1.89.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 209767
    family = "blend"
    description = "Equal-risk blend of lap_d16014f54375_blend and sp10_lead_lag_118582 | network link: their monthly returns correlate +0.28, estimated blend Sharpe 1.89."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "SPY", "QQQ", "HYG", "IEF", "GLD", "IWM"]
    trade_symbols = ["XLK", "TLT", "QQQ", "IEF"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'IWM'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
