"""Backlog idea #53213 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of mix30195_ratio__ibs_re and sp5_amihud_regime_51121 | network link: their monthly returns correlate +0.20, estimated blend Sharpe 1.86.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53213
    family = "blend"
    description = "Equal-risk blend of mix30195_ratio__ibs_re and sp5_amihud_regime_51121 | network link: their monthly returns correlate +0.20, estimated blend Sharpe 1.86."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "SPY", "UPRO", "IWM", "GLD"]
    trade_symbols = ["QQQ", "IEF", "UPRO", "SPY", "GLD"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['UPRO', 'SPY'], 'params': {'entry': 0.158, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SPY', 'GLD'], 'params': {'gauge': 'IWM', 'risk_on': 'SPY', 'risk_off': 'GLD', 'n': 5, 'lookback': 504, 'q': 0.8, 'mode': 'rebound', 'trend': 0, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['SPY', 'GLD']}], 'risk_parity': True}
    overlays = []
