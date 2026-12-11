"""Backlog idea #141378 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of mix139839_ratio__ibs_re and sp7_lead_lag_71552 | network link: their monthly returns correlate +0.07, estimated blend Sharpe 1.91.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 141378
    family = "blend"
    description = "Equal-risk blend of mix139839_ratio__ibs_re and sp7_lead_lag_71552 | network link: their monthly returns correlate +0.07, estimated blend Sharpe 1.91."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "TLT", "XLK", "LQD", "SHY", "SPY"]
    trade_symbols = ["QQQ", "TLT", "XLK", "IEF"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 150, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.792, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'IEF', 'SPY'], 'params': {'leader': 'LQD', 'n': 106, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
