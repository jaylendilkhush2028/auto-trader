"""Backlog idea #336248 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_e3ca29fae245_blend and sp18_flight_to_safety_regime_217053 | network link: their monthly returns correlate +0.25, estimated blend Sharpe 1.81.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 336248
    family = "blend"
    description = "Equal-risk blend of lap_e3ca29fae245_blend and sp18_flight_to_safety_regime_217053 | network link: their monthly returns correlate +0.25, estimated blend Sharpe 1.81."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLI", "XLU", "SPY", "TLT", "QQQ", "SMH", "IEF", "IWM", "GLD"]
    trade_symbols = ["SPY", "TLT", "QQQ", "SMH", "GLD"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 10, 'trend': 150}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'flight_to_safety_regime', 'symbols': ['IEF', 'IWM', 'QQQ', 'GLD', 'SPY'], 'params': {'stock': 'IWM', 'haven': 'IEF', 'risk_on': 'QQQ', 'risk_off': 'GLD', 'z': 1.5, 'vol': 126, 'n': 5, 'k': 4, 'trend': 0, 'freq': 'M'}, 'overlays': ['vol_target'], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
