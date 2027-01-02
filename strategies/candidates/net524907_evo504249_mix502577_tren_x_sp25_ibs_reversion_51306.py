"""Backlog idea #524907 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo504249_mix502577_trend__correl and sp25_ibs_reversion_513066 | network link: their monthly returns correlate -0.01, estimated blend Sharpe 1.95.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 524907
    family = "blend"
    description = "Equal-risk blend of evo504249_mix502577_trend__correl and sp25_ibs_reversion_513066 | network link: their monthly returns correlate -0.01, estimated blend Sharpe 1.95."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SPY", "QQQ", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "TQQQ"]
    trade_symbols = ["SPY", "QQQ", "GLD", "TQQQ", "IEF", "XLK"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 60, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 504}, 'overlays': ['kelly'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 15, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
