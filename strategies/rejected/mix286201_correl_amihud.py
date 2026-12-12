"""Backlog idea #286201 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp14_correlation_regime_166978; sp15_amihud_regime_178816.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 286201
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp14_correlation_regime_166978; sp15_amihud_regime_178816."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "TQQQ", "IWM", "SMH", "GLD", "UPRO", "IEF"]
    trade_symbols = ["TQQQ", "UPRO", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 202, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'UPRO', 'IEF'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 34, 'lookback': 252, 'q': 0.75, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': False}
    overlays = []
