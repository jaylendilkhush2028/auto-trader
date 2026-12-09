"""Backlog idea #95359 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix77728_correlation_regime; sp7_semivariance_regime_74300.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95359
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix77728_correlation_regime; sp7_semivariance_regime_74300."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "QQQ", "TQQQ", "UPRO", "GLD"]
    trade_symbols = ["TQQQ", "UPRO", "GLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'QQQ', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 12, 'lookback': 302, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'semivariance_regime', 'symbols': ['QQQ', 'UPRO', 'GLD'], 'params': {'gauge': 'QQQ', 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 21, 'lookback': 126, 'q': 0.6, 'mode': 'scale', 'target': 0.1, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}], 'risk_parity': False}
    overlays = []
