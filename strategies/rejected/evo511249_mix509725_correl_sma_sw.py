"""Backlog idea #511249 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix429360_correlation_regime; sp24_sma_switch_496226 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 511249
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix429360_correlation_regime; sp24_sma_switch_496226 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "TQQQ", "QLD", "GLD", "SPY"]
    trade_symbols = ["TQQQ", "IEF", "QQQ", "GLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'QLD', 'GLD'], 'params': {'on': 'QQQ', 'n': 131, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': False}
    overlays = ['crash_vol']
