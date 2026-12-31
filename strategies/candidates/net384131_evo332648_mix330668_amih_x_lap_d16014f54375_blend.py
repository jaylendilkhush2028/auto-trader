"""Backlog idea #384131 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo332648_mix330668_amihud_trend_ and lap_d16014f54375_blend | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.98.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 384131
    family = "blend"
    description = "Equal-risk blend of evo332648_mix330668_amihud_trend_ and lap_d16014f54375_blend | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.98."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["IWM", "SMH", "GLD", "SPY", "QQQ", "XLK", "TQQQ", "TLT"]
    trade_symbols = ["SMH", "GLD", "SPY", "QQQ", "XLK", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 42, 'lookback': 151, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 8}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD', 'XLK', 'TQQQ'], 'params': {'on': 'SPY', 'trend': 100, 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
