"""Backlog idea #491991 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of mix139839_ratio__ibs_re and mix489833_amihud_dollar | network link: their monthly returns correlate +0.14, estimated blend Sharpe 1.96.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 491991
    family = "blend"
    description = "Equal-risk blend of mix139839_ratio__ibs_re and mix489833_amihud_dollar | network link: their monthly returns correlate +0.14, estimated blend Sharpe 1.96."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "TLT", "XLK", "SPY", "IWM", "TQQQ", "DIA", "UUP", "SMH"]
    trade_symbols = ["QQQ", "TLT", "XLK", "DIA", "SMH", "IEF"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 150, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.792, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['SPY', 'IWM', 'TQQQ', 'DIA'], 'params': {'gauge': 'SPY', 'risk_on': 'DIA', 'risk_off': 'cash', 'n': 42, 'lookback': 252, 'q': 0.8, 'mode': 'rebound', 'trend': 19, 'freq': 'W', 'fast': 4}, 'overlays': ['crash_vol'], 'trade_symbols': ['DIA']}, {'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'SMH', 'IEF', 'SPY'], 'params': {'dollar': 'UUP', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 202, 'signal': 'pct', 'thr': 0.075, 'ma': 150, 'lookback': 504, 'scale': False, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['SMH', 'IEF']}], 'risk_parity': True}
    overlays = []
