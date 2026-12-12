"""Backlog idea #186183 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of mix142998_lead_l_ratio__ibs_re and sp15_inflation_surge_regime_179860 | network link: their monthly returns correlate +0.06, estimated blend Sharpe 2.11.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 186183
    family = "blend"
    description = "Equal-risk blend of mix142998_lead_l_ratio__ibs_re and sp15_inflation_surge_regime_179860 | network link: their monthly returns correlate +0.06, estimated blend Sharpe 2.11."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["LQD", "XLK", "IEF", "QQQ", "SHY", "XLI", "XLU", "TLT", "SPY", "TQQQ", "DBC", "QLD"]
    trade_symbols = ["QQQ", "IEF", "SPY", "TLT", "TQQQ", "QLD", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'IEF', 'QQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TLT', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 124, 'risk_on': ['SPY'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'inflation_surge_regime', 'symbols': ['DBC', 'QLD', 'SHY', 'SPY'], 'params': {'gauge': 'commodities', 'growth': 'QLD', 'hedge': 'SHY', 'n': 21, 'signal': 'ret', 'thr': 0.02, 'lookback': 504, 'trend': 0, 'freq': 'D'}, 'overlays': ['vol_target'], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': True}
    overlays = []
