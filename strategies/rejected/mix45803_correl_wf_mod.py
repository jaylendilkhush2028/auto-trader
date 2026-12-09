"""Backlog idea #45803 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_correlation_regime_29059; sp1_wf_model_26353.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45803
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_correlation_regime_29059; sp1_wf_model_26353."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "GLD", "SMH"]
    trade_symbols = ["TQQQ", "GLD", "SMH"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 10, 'lookback': 504, 'q': 0.8, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'lasso', 'refit': 158}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
