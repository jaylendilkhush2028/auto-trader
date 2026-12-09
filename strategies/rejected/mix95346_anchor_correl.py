"""Backlog idea #95346 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto57464_anchor_52w; sp5_correlation_regime_50049.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95346
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto57464_anchor_52w; sp5_correlation_regime_50049."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "TQQQ", "GLD", "SPY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'parts': [{'family': 'anchor_52w', 'symbols': ['IWM', 'TQQQ', 'GLD', 'SPY'], 'params': {'anchor': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'window': 189, 'hist': 756, 'beta': 0.75, 'mode': 'level', 'freq': 'D', 'thr': 0.48, 'q': 0.75}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'QQQ', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 10, 'lookback': 302, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ']}], 'risk_parity': False}
    overlays = []
