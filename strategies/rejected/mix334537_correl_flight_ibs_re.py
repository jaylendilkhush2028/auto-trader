"""Backlog idea #334537 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp14_correlation_regime_166978; sp18_flight_to_safety_regime_216852; sp10_ibs_reversion_115959.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 334537
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp14_correlation_regime_166978; sp18_flight_to_safety_regime_216852; sp10_ibs_reversion_115959."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "TQQQ", "QQQ", "TLT"]
    trade_symbols = ["TQQQ", "QQQ"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 202, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'flight_to_safety_regime', 'symbols': ['QQQ', 'TLT'], 'params': {'stock': 'QQQ', 'haven': 'TLT', 'risk_on': 'QQQ', 'risk_off': 'cash', 'z': 2.0, 'vol': 63, 'n': 5, 'k': 2, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
