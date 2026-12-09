"""Backlog idea #95414 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp7_semivariance_regime_74292; sp5_correlation_regime_50218.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95414
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp7_semivariance_regime_74292; sp5_correlation_regime_50218."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DIA", "SMH", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "GLD", "TQQQ"]
    trade_symbols = ["SMH", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'semivariance_regime', 'symbols': ['DIA', 'SMH'], 'params': {'gauge': 'DIA', 'risk_on': 'SMH', 'risk_off': 'cash', 'n': 10, 'lookback': 756, 'q': 0.7, 'mode': 'good_out', 'target': 0.2, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 12, 'lookback': 88, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
