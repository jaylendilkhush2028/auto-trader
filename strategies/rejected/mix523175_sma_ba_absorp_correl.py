"""Backlog idea #523175 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_band_tqqq_200_0p05; sp25_absorption_regime_517348; ix469364_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 523175
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_band_tqqq_200_0p05; sp25_absorption_regime_517348; ix469364_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "EFA", "EEM", "TLT", "GLD", "DBC", "XLK", "XLP", "XLF", "XLE", "XLV", "XLY", "XLI", "XLU", "XLB", "QQQ", "SHY"]
    trade_symbols = ["TQQQ", "XLK", "XLP", "SHY"]
    params = {'parts': [{'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.05}, 'overlays': [], 'trade_symbols': None}, {'family': 'absorption_regime', 'symbols': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC', 'XLK', 'XLP'], 'params': {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'n': 126, 'top': 1, 'fast': 21, 'slow': 252, 'enter': 0.75, 'exit': 0.5, 'risk_on': 'XLK', 'risk_off': 'XLP', 'trend': 200, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['XLK', 'XLP']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 13, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
