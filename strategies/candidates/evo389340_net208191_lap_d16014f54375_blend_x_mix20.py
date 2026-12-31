"""Backlog idea #389340 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_d16014f54375_blend and mix206757_correl_ratio_ | network link: their monthly returns correlate +0.23, estimated blend Sharpe 1.99 | mutation: add overlay (half size in high-volatility markets).
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 389340
    family = "blend"
    description = "Equal-risk blend of lap_d16014f54375_blend and mix206757_correl_ratio_ | network link: their monthly returns correlate +0.23, estimated blend Sharpe 1.99 | mutation: add overlay (half size in high-volatility markets)."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "SPY", "QQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY", "TQQQ", "IWM", "GLD"]
    trade_symbols = ["XLK", "TLT", "QQQ", "TQQQ", "SHY", "GLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SHY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 9, 'lookback': 189, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['IWM', 'SPY', 'QQQ', 'GLD'], 'params': {'num': 'IWM', 'den': 'SPY', 'n': 250, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': True}
    overlays = ['crash_vol']
