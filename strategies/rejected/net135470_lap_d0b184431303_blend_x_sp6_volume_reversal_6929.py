"""Backlog idea #135470 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_d0b184431303_blend and sp6_volume_reversal_69294 | network link: their monthly returns correlate +0.12, estimated blend Sharpe 1.86.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 135470
    family = "blend"
    description = "Equal-risk blend of lap_d0b184431303_blend and sp6_volume_reversal_69294 | network link: their monthly returns correlate +0.12, estimated blend Sharpe 1.86."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "HYG", "SPY", "QQQ", "QLD", "GLD"]
    trade_symbols = ["XLK", "TLT", "SPY", "QLD", "GLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 150}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'SPY', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.2, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'volume_reversal', 'symbols': ['QQQ', 'QLD', 'GLD', 'SPY'], 'params': {'gauge': 'QQQ', 'risk_on': 'QLD', 'risk_off': 'GLD', 'k': 10, 'vol_n': 50, 'hi': 1.2, 'lo': 0.8, 'move': 0.01, 'mode': 'dip', 'hold': 21, 'trend': 200, 'freq': 'D'}, 'overlays': ['vol_target'], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': True}
    overlays = []
