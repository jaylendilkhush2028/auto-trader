"""Backlog idea #102415 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto57763_correlation_regime; sp5_amihud_regime_51173.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 102415
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto57763_correlation_regime; sp5_amihud_regime_51173."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY", "TQQQ", "TLT", "SPY", "QLD", "GLD"]
    trade_symbols = ["TQQQ", "TLT", "QLD", "GLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SHY', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 9, 'lookback': 189, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'amihud_regime', 'symbols': ['SPY', 'QLD', 'GLD'], 'params': {'gauge': 'SPY', 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 21, 'lookback': 126, 'q': 0.85, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 2}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': False}
    overlays = []
