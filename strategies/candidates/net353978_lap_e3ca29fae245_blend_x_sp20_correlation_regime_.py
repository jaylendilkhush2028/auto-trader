"""Backlog idea #353978 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_e3ca29fae245_blend and sp20_correlation_regime_238325 | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.84.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 353978
    family = "blend"
    description = "Equal-risk blend of lap_e3ca29fae245_blend and sp20_correlation_regime_238325 | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.84."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLI", "XLU", "SPY", "TLT", "QQQ", "SMH", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB", "SHY", "GLD"]
    trade_symbols = ["SPY", "TLT", "QQQ", "SMH", "SHY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 10, 'trend': 150}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'QQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'SHY', 'n': 12, 'lookback': 1210, 'q': 0.6, 'trend': 200, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'SHY']}], 'risk_parity': True}
    overlays = []
