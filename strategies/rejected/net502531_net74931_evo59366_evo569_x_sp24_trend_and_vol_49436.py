"""Backlog idea #502531 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of net74931_evo59366_evo56959_mix553_x_ix60689_stock_bond_corr_ and sp24_trend_and_vol_494366 | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.94.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 502531
    family = "blend"
    description = "Equal-risk blend of net74931_evo59366_evo56959_mix553_x_ix60689_stock_bond_corr_ and sp24_trend_and_vol_494366 | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.94."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "TLT", "SPY", "QQQ", "SHY", "GLD", "TQQQ"]
    trade_symbols = ["SSO", "TLT", "XLK", "SPY", "QQQ", "SHY", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'TLT', 'n': 10, 'lookback': 126, 'q': 0.75, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SSO', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.158, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 5, 'trend': 200}, 'overlays': ['atr_size'], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'SHY', 'GLD', 'TQQQ'], 'params': {'on': 'SPY', 'trend': 200, 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'long_n': 158}, 'overlays': ['crash_vol', 'atr_size', 'vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
