"""Backlog idea #394727 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo366504_mix362989_dollar_trend_ and evo368151_evo295533_mix294117_ibs_re_ratio_ | network link: their monthly returns correlate +0.29, estimated blend Sharpe 1.86.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 394727
    family = "blend"
    description = "Equal-risk blend of evo366504_mix362989_dollar_trend_ and evo368151_evo295533_mix294117_ibs_re_ratio_ | network link: their monthly returns correlate +0.29, estimated blend Sharpe 1.86."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["UUP", "SMH", "IEF", "SPY", "QQQ", "GLD", "TQQQ", "XLI", "XLU", "TLT"]
    trade_symbols = ["SMH", "IEF", "SPY", "QQQ", "GLD", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'SMH', 'IEF', 'SPY'], 'params': {'dollar': 'UUP', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 252, 'signal': 'pct', 'thr': 0.15, 'ma': 150, 'lookback': 504, 'scale': False, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 31, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 176}, 'overlays': ['atr_size', 'market_trend'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TLT', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 125, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
