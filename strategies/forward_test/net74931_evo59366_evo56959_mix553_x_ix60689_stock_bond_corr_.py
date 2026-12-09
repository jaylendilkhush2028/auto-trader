"""Backlog idea #74931 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo59366_evo56959_mix55311_correl_ibs_re and ix60689_stock_bond_corr_regime | network link: their monthly returns correlate +0.28, estimated blend Sharpe 1.93.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 74931
    family = "blend"
    description = "Equal-risk blend of evo59366_evo56959_mix55311_correl_ibs_re and ix60689_stock_bond_corr_regime | network link: their monthly returns correlate +0.28, estimated blend Sharpe 1.93."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "TLT"]
    trade_symbols = ["SSO", "TLT", "XLK"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'TLT', 'n': 10, 'lookback': 126, 'q': 0.75, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SSO', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.158, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 5, 'trend': 200}, 'overlays': ['atr_size'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
