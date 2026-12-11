"""Backlog idea #152384 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of mix142998_lead_l_ratio__ibs_re and sp12_macro_momentum_regime_147035 | network link: their monthly returns correlate +0.28, estimated blend Sharpe 2.06.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 152384
    family = "blend"
    description = "Equal-risk blend of mix142998_lead_l_ratio__ibs_re and sp12_macro_momentum_regime_147035 | network link: their monthly returns correlate +0.28, estimated blend Sharpe 2.06."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["LQD", "XLK", "IEF", "QQQ", "SHY", "XLI", "XLU", "TLT", "SPY", "TQQQ", "XLY", "XLP", "DBC", "DIA"]
    trade_symbols = ["QQQ", "IEF", "SPY", "TLT", "TQQQ", "DIA"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'IEF', 'QQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TLT', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 124, 'risk_on': ['SPY'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'macro_momentum_regime', 'symbols': ['XLI', 'XLY', 'XLU', 'XLP', 'DBC', 'IEF', 'DIA'], 'params': {'gauges': ['growth', 'commodities', 'rates'], 'risk_on': 'DIA', 'risk_off': 'IEF', 'n': 21, 'thr': 0.6667, 'mode': 'scale', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['DIA', 'IEF']}], 'risk_parity': True}
    overlays = []
