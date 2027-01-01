"""Backlog idea #430074 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix374626_dollar_cycle_regime; ix374611_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430074
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix374626_dollar_cycle_regime; ix374611_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["UUP", "QQQ", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "SPY", "QLD"]
    trade_symbols = ["QQQ", "GLD", "QLD"]
    params = {'parts': [{'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'QQQ', 'GLD'], 'params': {'dollar': 'UUP', 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 315, 'signal': 'pct', 'thr': 0.0, 'ma': 100, 'lookback': 756, 'scale': False, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SPY', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 13, 'lookback': 1361, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': ['scale_out'], 'trade_symbols': ['QLD']}], 'risk_parity': False}
    overlays = []
