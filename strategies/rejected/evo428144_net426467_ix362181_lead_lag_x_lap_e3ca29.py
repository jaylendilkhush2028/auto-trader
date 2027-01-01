"""Backlog idea #428144 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of ix362181_lead_lag and lap_e3ca29fae245_blend | network link: their monthly returns correlate +0.13, estimated blend Sharpe 1.97 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428144
    family = "blend"
    description = "Equal-risk blend of ix362181_lead_lag and lap_e3ca29fae245_blend | network link: their monthly returns correlate +0.13, estimated blend Sharpe 1.97 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["LQD", "QQQ", "TLT", "GLD", "IEF", "SHY", "XLI", "XLU", "SPY", "SMH"]
    trade_symbols = ["QQQ", "SHY", "SPY", "TLT", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'GLD', 'IEF', 'SHY'], 'params': {'leader': 'LQD', 'n': 94, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['atr_size'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 10, 'trend': 150}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['market_trend']
