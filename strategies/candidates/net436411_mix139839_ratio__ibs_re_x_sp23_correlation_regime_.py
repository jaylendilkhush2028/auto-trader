"""Backlog idea #436411 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of mix139839_ratio__ibs_re and sp23_correlation_regime_432276 | network link: their monthly returns correlate +0.02, estimated blend Sharpe 1.85.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 436411
    family = "blend"
    description = "Equal-risk blend of mix139839_ratio__ibs_re and sp23_correlation_regime_432276 | network link: their monthly returns correlate +0.02, estimated blend Sharpe 1.85."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB", "UPRO", "SPY"]
    trade_symbols = ["QQQ", "TLT", "XLK", "SPY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 150, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.792, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'cash', 'n': 10, 'lookback': 504, 'q': 0.85, 'trend': 125, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SPY']}], 'risk_parity': True}
    overlays = []
