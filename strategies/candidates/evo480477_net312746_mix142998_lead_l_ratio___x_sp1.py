"""Backlog idea #480477 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of mix142998_lead_l_ratio__ibs_re and sp17_correlation_regime_202111 | network link: their monthly returns correlate +0.21, estimated blend Sharpe 2.05 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 480477
    family = "blend"
    description = "Equal-risk blend of mix142998_lead_l_ratio__ibs_re and sp17_correlation_regime_202111 | network link: their monthly returns correlate +0.21, estimated blend Sharpe 2.05 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["LQD", "XLK", "IEF", "QQQ", "SHY", "XLI", "XLU", "TLT", "SPY", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB", "DIA", "GLD"]
    trade_symbols = ["QQQ", "IEF", "SPY", "TLT", "TQQQ", "DIA", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'IEF', 'QQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TLT', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 124, 'risk_on': ['SPY'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'TLT', 'DIA', 'IEF', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'DIA', 'risk_off': 'GLD', 'n': 12, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'W'}, 'overlays': ['atr_size'], 'trade_symbols': ['DIA', 'GLD']}], 'risk_parity': True}
    overlays = ['market_trend']
