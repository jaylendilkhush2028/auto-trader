"""Backlog idea #138207 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp7_ibs_reversion_70588; ix43774_lead_lag; auto57618_correlation_regime | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 138207
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp7_ibs_reversion_70588; ix43774_lead_lag; auto57618_correlation_regime | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "LQD", "TQQQ", "SHY", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "TLT", "QLD", "SPY"]
    trade_symbols = ["XLK", "TQQQ", "SHY", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.225, 'exit': 0.4, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 79, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'TLT', 'QLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 15, 'lookback': 252, 'q': 0.8, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': True}
    overlays = ['crash_vol']
