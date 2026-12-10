"""Backlog idea #172636 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp5_correlation_regime_50047; sp14_dollar_cycle_regime_169067.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 172636
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp5_correlation_regime_50047; sp14_dollar_cycle_regime_169067."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "GLD", "TLT", "TQQQ", "UUP"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TLT', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 15, 'lookback': 252, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'TQQQ', 'TLT'], 'params': {'dollar': 'UUP', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 252, 'signal': 'ret', 'thr': 0.0, 'ma': 200, 'lookback': 756, 'scale': False, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
