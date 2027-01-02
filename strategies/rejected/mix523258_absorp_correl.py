"""Backlog idea #523258 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp25_absorption_regime_517215; auto486348_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 523258
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp25_absorption_regime_517215; auto486348_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IWM", "EFA", "EEM", "SMH", "XLU", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLB", "QQQ", "IEF", "TQQQ", "GLD"]
    trade_symbols = ["SMH", "XLU", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'absorption_regime', 'symbols': ['SPY', 'IWM', 'EFA', 'EEM', 'SMH', 'XLU'], 'params': {'members': ['SPY', 'IWM', 'EFA', 'EEM'], 'n': 126, 'top': 1, 'fast': 15, 'slow': 504, 'enter': 0.5, 'exit': 0.0, 'risk_on': 'SMH', 'risk_off': 'XLU', 'trend': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['SMH', 'XLU']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
