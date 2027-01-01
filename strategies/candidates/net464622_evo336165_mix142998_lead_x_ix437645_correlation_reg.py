"""Backlog idea #464622 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo336165_mix142998_lead_l_ratio__ibs_re and ix437645_correlation_regime | network link: their monthly returns correlate +0.10, estimated blend Sharpe 2.05.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 464622
    family = "blend"
    description = "Equal-risk blend of evo336165_mix142998_lead_l_ratio__ibs_re and ix437645_correlation_regime | network link: their monthly returns correlate +0.10, estimated blend Sharpe 2.05."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["LQD", "XLK", "IEF", "QQQ", "SHY", "XLI", "XLU", "TLT", "SPY", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB", "DIA", "SMH"]
    trade_symbols = ["QQQ", "IEF", "SPY", "TLT", "TQQQ", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'IEF', 'QQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TLT', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 124, 'risk_on': ['SPY'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'cash', 'n': 24, 'lookback': 158, 'q': 0.595, 'trend': 0, 'freq': 'D'}, 'overlays': ['time_exit'], 'trade_symbols': ['SMH']}], 'risk_parity': True}
    overlays = []
