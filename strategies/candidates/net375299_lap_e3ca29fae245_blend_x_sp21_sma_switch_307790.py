"""Backlog idea #375299 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_e3ca29fae245_blend and sp21_sma_switch_307790 | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.79.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 375299
    family = "blend"
    description = "Equal-risk blend of lap_e3ca29fae245_blend and sp21_sma_switch_307790 | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.79."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLI", "XLU", "SPY", "TLT", "QQQ", "SMH", "TQQQ", "GLD", "IWM", "DIA", "QLD"]
    trade_symbols = ["SPY", "TLT", "QQQ", "SMH", "QLD", "GLD"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 10, 'trend': 150}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'GLD', 'IWM', 'DIA', 'QLD'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': True}
    overlays = []
