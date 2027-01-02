"""Backlog idea #509576 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto486149_correlation_regime; sp24_sma_switch_495341; sp24_sma_cross_495309 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 509576
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto486149_correlation_regime; sp24_sma_switch_495341; sp24_sma_cross_495309 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "TQQQ", "SHY", "SPY", "QLD", "GLD", "SMH"]
    trade_symbols = ["TQQQ", "SHY", "QLD", "GLD", "SMH"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'SHY', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 4, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'QLD', 'GLD'], 'params': {'on': 'QQQ', 'n': 500, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'sma_cross', 'symbols': ['SMH'], 'params': {'fast': 18, 'slow': 200}, 'overlays': ['atr_filter'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['crash_vol']
