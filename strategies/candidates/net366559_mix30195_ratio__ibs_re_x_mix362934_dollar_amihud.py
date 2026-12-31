"""Backlog idea #366559 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of mix30195_ratio__ibs_re and mix362934_dollar_amihud | network link: their monthly returns correlate +0.28, estimated blend Sharpe 2.00.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 366559
    family = "blend"
    description = "Equal-risk blend of mix30195_ratio__ibs_re and mix362934_dollar_amihud | network link: their monthly returns correlate +0.28, estimated blend Sharpe 2.00."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "SPY", "UPRO", "UUP", "SMH", "IWM", "GLD"]
    trade_symbols = ["QQQ", "IEF", "UPRO", "SMH", "GLD"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['UPRO', 'SPY'], 'params': {'entry': 0.158, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO']}, {'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'SMH', 'IEF', 'SPY'], 'params': {'dollar': 'UUP', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 378, 'signal': 'pct', 'thr': 0.1, 'ma': 150, 'lookback': 504, 'scale': False, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 21, 'lookback': 252, 'q': 0.75, 'mode': 'rebound', 'trend': 400, 'freq': 'W', 'fast': 2}, 'overlays': ['scale_out'], 'trade_symbols': ['SMH', 'GLD']}], 'risk_parity': True}
    overlays = []
