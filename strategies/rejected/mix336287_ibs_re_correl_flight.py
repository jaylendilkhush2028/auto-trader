"""Backlog idea #336287 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp10_ibs_reversion_115959; sp14_correlation_regime_167538; sp18_flight_to_safety_regime_217057.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 336287
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp10_ibs_reversion_115959; sp14_correlation_regime_167538; sp18_flight_to_safety_regime_217057."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "UPRO", "SPY", "SMH", "IWM", "GLD"]
    trade_symbols = ["TQQQ", "IEF", "SPY", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF', 'UPRO', 'SPY', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 529, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'flight_to_safety_regime', 'symbols': ['IEF', 'IWM', 'SPY', 'GLD'], 'params': {'stock': 'IWM', 'haven': 'IEF', 'risk_on': 'SPY', 'risk_off': 'GLD', 'z': 1.25, 'vol': 63, 'n': 10, 'k': 4, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SPY', 'GLD']}], 'risk_parity': False}
    overlays = []
