"""Backlog idea #152388 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_e3ca29fae245_blend and sp7_volume_reversal_73430 | network link: their monthly returns correlate +0.25, estimated blend Sharpe 1.84.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 152388
    family = "blend"
    description = "Equal-risk blend of lap_e3ca29fae245_blend and sp7_volume_reversal_73430 | network link: their monthly returns correlate +0.25, estimated blend Sharpe 1.84."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLI", "XLU", "SPY", "TLT", "QQQ", "SMH", "DIA"]
    trade_symbols = ["SPY", "TLT", "QQQ", "SMH"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 10, 'trend': 150}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'volume_reversal', 'symbols': ['DIA', 'QQQ', 'TLT', 'SPY'], 'params': {'gauge': 'DIA', 'risk_on': 'QQQ', 'risk_off': 'TLT', 'k': 1, 'vol_n': 150, 'hi': 1.2, 'lo': 1.0, 'move': 0.02, 'mode': 'filter', 'hold': 5, 'trend': 25, 'freq': 'D'}, 'overlays': ['vol_target'], 'trade_symbols': ['QQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
