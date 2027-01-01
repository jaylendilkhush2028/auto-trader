"""Backlog idea #436471 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_band_tqqq_200_0p05; sp23_correlation_regime_432218.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 436471
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_band_tqqq_200_0p05; sp23_correlation_regime_432218."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH", "IEF", "DIA", "SHY", "GLD", "TLT"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'parts': [{'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.05}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH', 'IEF', 'DIA', 'SHY', 'GLD', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 17, 'lookback': 252, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
