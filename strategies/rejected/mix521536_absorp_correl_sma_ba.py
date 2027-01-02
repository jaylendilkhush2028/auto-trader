"""Backlog idea #521536 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp25_absorption_regime_517281; ix429360_correlation_regime; g_band_tqqq_200_0p03.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 521536
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp25_absorption_regime_517281; ix429360_correlation_regime; g_band_tqqq_200_0p03."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IWM", "EFA", "EEM", "SMH", "XLU", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLB", "QQQ", "IEF", "TQQQ"]
    trade_symbols = ["SMH", "XLU", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'absorption_regime', 'symbols': ['SPY', 'IWM', 'EFA', 'EEM', 'SMH', 'XLU'], 'params': {'members': ['SPY', 'IWM', 'EFA', 'EEM'], 'n': 126, 'top': 2, 'fast': 10, 'slow': 126, 'enter': 1.5, 'exit': 0.0, 'risk_on': 'SMH', 'risk_off': 'XLU', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'XLU']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.03}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
