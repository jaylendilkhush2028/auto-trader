"""Backlog idea #482221 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_d16014f54375_blend and mix478933_trend__lead_l | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.92 | mutation: add overlay (half size in high-volatility markets).
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 482221
    family = "blend"
    description = "Equal-risk blend of lap_d16014f54375_blend and mix478933_trend__lead_l | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.92 | mutation: add overlay (half size in high-volatility markets)."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "SPY", "QQQ", "GLD", "TQQQ", "LQD", "QLD", "SHY"]
    trade_symbols = ["XLK", "TLT", "QQQ", "SPY", "GLD", "TQQQ", "QLD", "SHY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD', 'TQQQ'], 'params': {'on': 'SPY', 'trend': 100, 'n': 30, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'long_n': 202}, 'overlays': ['atr_size'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': True}
    overlays = ['crash_vol']
