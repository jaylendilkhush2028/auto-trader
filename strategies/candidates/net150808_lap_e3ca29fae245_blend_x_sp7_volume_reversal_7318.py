"""Backlog idea #150808 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_e3ca29fae245_blend and sp7_volume_reversal_73186 | network link: their monthly returns correlate +0.23, estimated blend Sharpe 1.85.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 150808
    family = "blend"
    description = "Equal-risk blend of lap_e3ca29fae245_blend and sp7_volume_reversal_73186 | network link: their monthly returns correlate +0.23, estimated blend Sharpe 1.85."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLI", "XLU", "SPY", "TLT", "QQQ", "SMH", "QLD", "IEF"]
    trade_symbols = ["SPY", "TLT", "QQQ", "SMH", "IEF"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 10, 'trend': 150}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'volume_reversal', 'symbols': ['SPY', 'QLD', 'IEF', 'QQQ'], 'params': {'gauge': 'SPY', 'risk_on': 'QQQ', 'risk_off': 'IEF', 'k': 3, 'vol_n': 200, 'hi': 1.5, 'lo': 0.7, 'move': 0.0, 'mode': 'filter', 'hold': 1, 'trend': 50, 'freq': 'W'}, 'overlays': ['vol_target'], 'trade_symbols': ['QQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
