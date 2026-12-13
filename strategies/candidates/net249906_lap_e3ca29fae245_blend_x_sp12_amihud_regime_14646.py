"""Backlog idea #249906 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_e3ca29fae245_blend and sp12_amihud_regime_146466 | network link: their monthly returns correlate +0.24, estimated blend Sharpe 1.83.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 249906
    family = "blend"
    description = "Equal-risk blend of lap_e3ca29fae245_blend and sp12_amihud_regime_146466 | network link: their monthly returns correlate +0.24, estimated blend Sharpe 1.83."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLI", "XLU", "SPY", "TLT", "QQQ", "SMH", "IWM", "GLD"]
    trade_symbols = ["SPY", "TLT", "QQQ", "SMH", "GLD"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 10, 'trend': 150}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 42, 'lookback': 126, 'q': 0.9, 'mode': 'rebound', 'trend': 312, 'freq': 'W', 'fast': 5}, 'overlays': ['atr_size'], 'trade_symbols': ['SMH', 'GLD']}], 'risk_parity': True}
    overlays = []
