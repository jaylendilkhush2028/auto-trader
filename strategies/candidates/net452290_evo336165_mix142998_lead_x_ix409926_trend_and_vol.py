"""Backlog idea #452290 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo336165_mix142998_lead_l_ratio__ibs_re and ix409926_trend_and_vol | network link: their monthly returns correlate +0.22, estimated blend Sharpe 1.98.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 452290
    family = "blend"
    description = "Equal-risk blend of evo336165_mix142998_lead_l_ratio__ibs_re and ix409926_trend_and_vol | network link: their monthly returns correlate +0.22, estimated blend Sharpe 1.98."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["LQD", "XLK", "IEF", "QQQ", "SHY", "XLI", "XLU", "TLT", "SPY", "TQQQ", "GLD"]
    trade_symbols = ["QQQ", "IEF", "SPY", "TLT", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'IEF', 'QQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TLT', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 124, 'risk_on': ['SPY'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 25, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 378}, 'overlays': ['atr_size', 'scale_out'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
