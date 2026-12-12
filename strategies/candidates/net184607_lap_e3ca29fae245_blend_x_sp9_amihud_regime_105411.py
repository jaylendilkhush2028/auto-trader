"""Backlog idea #184607 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_e3ca29fae245_blend and sp9_amihud_regime_105411 | network link: their monthly returns correlate +0.25, estimated blend Sharpe 1.81.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 184607
    family = "blend"
    description = "Equal-risk blend of lap_e3ca29fae245_blend and sp9_amihud_regime_105411 | network link: their monthly returns correlate +0.25, estimated blend Sharpe 1.81."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLI", "XLU", "SPY", "TLT", "QQQ", "SMH", "IWM", "GLD"]
    trade_symbols = ["SPY", "TLT", "QQQ", "SMH", "GLD"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 10, 'trend': 150}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'SPY'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 25, 'lookback': 252, 'q': 0.42, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}, 'overlays': ['vol_target'], 'trade_symbols': ['SMH', 'GLD']}], 'risk_parity': True}
    overlays = []
