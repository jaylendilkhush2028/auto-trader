"""Backlog idea #441840 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp23_correlation_regime_432048; ix383642_sma_switch.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 441840
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp23_correlation_regime_432048; ix383642_sma_switch."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT", "IEF", "SHY", "UPRO", "TQQQ", "GLD"]
    trade_symbols = ["UPRO", "IEF", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TLT', 'IEF', 'SHY', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 10, 'lookback': 126, 'q': 0.75, 'trend': 160, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'sma_switch', 'symbols': ['SPY', 'TQQQ', 'GLD', 'TLT'], 'params': {'on': 'SPY', 'n': 84, 'risk_on': ['TQQQ'], 'risk_off': ['TLT']}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
