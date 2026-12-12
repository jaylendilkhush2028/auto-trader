"""Backlog idea #181548 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_d16014f54375_blend and mix175833_lead_l_trend_ | network link: their monthly returns correlate +0.30, estimated blend Sharpe 1.97.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 181548
    family = "blend"
    description = "Equal-risk blend of lap_d16014f54375_blend and mix175833_lead_l_trend_ | network link: their monthly returns correlate +0.30, estimated blend Sharpe 1.97."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "SPY", "QQQ", "HYG", "SHY", "IEF", "TQQQ", "GLD"]
    trade_symbols = ["XLK", "TLT", "QQQ", "TQQQ", "SPY", "GLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'IEF', 'TLT', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD'], 'params': {'on': 'SPY', 'trend': 200, 'n': 30, 'risk_on': ['SPY'], 'risk_off': ['GLD'], 'long_n': 176}, 'overlays': ['atr_size'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
