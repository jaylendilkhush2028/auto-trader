"""Backlog idea #506025 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_e3ca29fae245_blend and sp24_turbulence_regime_498047 | network link: their monthly returns correlate +0.25, estimated blend Sharpe 1.88.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 506025
    family = "blend"
    description = "Equal-risk blend of lap_e3ca29fae245_blend and sp24_turbulence_regime_498047 | network link: their monthly returns correlate +0.25, estimated blend Sharpe 1.88."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLI", "XLU", "SPY", "TLT", "QQQ", "SMH", "IWM", "HYG", "LQD", "XLP"]
    trade_symbols = ["SPY", "TLT", "QQQ", "SMH", "XLP"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 10, 'trend': 150}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'QQQ', 'XLP'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'lookback': 126, 'smooth': 1, 'rank_n': 504, 'off_q': 0.7, 'on_q': 0.6, 'risk_on': 'QQQ', 'risk_off': 'XLP', 'trend': 0, 'freq': 'M'}, 'overlays': ['vol_target'], 'trade_symbols': ['QQQ', 'XLP']}], 'risk_parity': True}
    overlays = []
