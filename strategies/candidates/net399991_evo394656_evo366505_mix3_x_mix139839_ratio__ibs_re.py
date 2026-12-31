"""Backlog idea #399991 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo394656_evo366505_mix362989_dollar_trend_ and mix139839_ratio__ibs_re | network link: their monthly returns correlate +0.30, estimated blend Sharpe 1.84.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 399991
    family = "blend"
    description = "Equal-risk blend of evo394656_evo366505_mix362989_dollar_trend_ and mix139839_ratio__ibs_re | network link: their monthly returns correlate +0.30, estimated blend Sharpe 1.84."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["UUP", "SMH", "IEF", "SPY", "QQQ", "GLD", "XLI", "XLU", "TLT", "XLK"]
    trade_symbols = ["SMH", "IEF", "SPY", "QQQ", "GLD", "TLT", "XLK"]
    params = {'parts': [{'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'SMH', 'IEF', 'SPY'], 'params': {'dollar': 'UUP', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 252, 'signal': 'pct', 'thr': 0.15, 'ma': 150, 'lookback': 504, 'scale': False, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 31, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 176}, 'overlays': ['atr_size', 'market_trend'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 150, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.792, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
