"""Backlog idea #295555 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_b8a86cc5ab07_blend and sp16_ratio_regime_189796 | network link: their monthly returns correlate +0.13, estimated blend Sharpe 1.94.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 295555
    family = "blend"
    description = "Equal-risk blend of lap_b8a86cc5ab07_blend and sp16_ratio_regime_189796 | network link: their monthly returns correlate +0.13, estimated blend Sharpe 1.94."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD", "TLT"]
    trade_symbols = ["QQQ", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'xs_momentum', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'params': {'n': 252, 'skip': 0, 'top_k': 1, 'freq': 'W', 'abs_filter': True}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'GLD', 'SHY', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 125, 'risk_on': ['SPY'], 'risk_off': ['TLT']}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'TLT']}], 'risk_parity': True}
    overlays = []
