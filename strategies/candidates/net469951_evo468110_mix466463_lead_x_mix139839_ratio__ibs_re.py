"""Backlog idea #469951 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo468110_mix466463_lead_l_dollar and mix139839_ratio__ibs_re | network link: their monthly returns correlate +0.19, estimated blend Sharpe 1.99.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 469951
    family = "blend"
    description = "Equal-risk blend of evo468110_mix466463_lead_l_dollar and mix139839_ratio__ibs_re | network link: their monthly returns correlate +0.19, estimated blend Sharpe 1.99."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["LQD", "QQQ", "SHY", "IEF", "TLT", "UUP", "SMH", "XLI", "XLU", "XLK"]
    trade_symbols = ["QQQ", "SHY", "SMH", "IEF", "TLT", "XLK"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'IEF', 'TLT'], 'params': {'leader': 'LQD', 'n': 56, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'SMH', 'IEF'], 'params': {'dollar': 'UUP', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 252, 'signal': 'pct', 'thr': 0.16, 'ma': 150, 'lookback': 504, 'scale': False, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 150, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.792, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
