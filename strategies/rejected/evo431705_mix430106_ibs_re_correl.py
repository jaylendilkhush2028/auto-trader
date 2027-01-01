"""Backlog idea #431705 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp10_ibs_reversion_115959; ix371217_correlation_regime | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431705
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp10_ibs_reversion_115959; ix371217_correlation_regime | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "SPY"]
    trade_symbols = ["TQQQ", "QQQ", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 454, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': ['atr_size', 'crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}], 'risk_parity': True}
    overlays = ['crash_vol']
