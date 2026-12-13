"""Backlog idea #341586 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of mix139839_ratio__ibs_re and sp19_lead_lag_221518 | network link: their monthly returns correlate +0.09, estimated blend Sharpe 1.90.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 341586
    family = "blend"
    description = "Equal-risk blend of mix139839_ratio__ibs_re and sp19_lead_lag_221518 | network link: their monthly returns correlate +0.09, estimated blend Sharpe 1.90."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "TLT", "XLK", "LQD", "SMH", "SPY", "SHY"]
    trade_symbols = ["QQQ", "TLT", "XLK", "IEF"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 150, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.792, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'IEF', 'QQQ', 'SMH', 'SPY', 'SHY'], 'params': {'leader': 'LQD', 'n': 94, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
