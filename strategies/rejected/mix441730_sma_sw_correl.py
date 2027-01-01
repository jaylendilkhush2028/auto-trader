"""Backlog idea #441730 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix383642_sma_switch; ix379987_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 441730
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix383642_sma_switch; ix379987_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "TQQQ", "GLD", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY"]
    trade_symbols = ["TQQQ", "TLT", "SHY"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['SPY', 'TQQQ', 'GLD', 'TLT'], 'params': {'on': 'SPY', 'n': 84, 'risk_on': ['TQQQ'], 'risk_off': ['TLT']}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 21, 'lookback': 756, 'q': 0.99, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
