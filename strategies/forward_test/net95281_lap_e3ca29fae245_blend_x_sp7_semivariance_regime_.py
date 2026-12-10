"""Backlog idea #95281 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_e3ca29fae245_blend and sp7_semivariance_regime_74227 | network link: their monthly returns correlate +0.24, estimated blend Sharpe 1.75.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95281
    family = "blend"
    description = "Equal-risk blend of lap_e3ca29fae245_blend and sp7_semivariance_regime_74227 | network link: their monthly returns correlate +0.24, estimated blend Sharpe 1.75."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLI", "XLU", "SPY", "TLT", "QQQ", "SMH", "IWM", "DIA", "SHY"]
    trade_symbols = ["SPY", "TLT", "QQQ", "SMH", "DIA", "SHY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 10, 'trend': 150}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'semivariance_regime', 'symbols': ['IWM', 'DIA', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'DIA', 'risk_off': 'SHY', 'n': 21, 'lookback': 504, 'q': 0.6, 'mode': 'switch', 'target': 0.12, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['DIA', 'SHY']}], 'risk_parity': True}
    overlays = []
