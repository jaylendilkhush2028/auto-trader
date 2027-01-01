"""Backlog idea #430128 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix372842_correlation_regime; ix372964_xs_13612w.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430128
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix372842_correlation_regime; ix372964_xs_13612w."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "TLT", "SSO", "TQQQ", "GLD"]
    trade_symbols = ["TQQQ", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'TLT', 'SSO', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 22, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': ['scale_out', 'atr_filter'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'xs_13612w', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'params': {'top_k': 5, 'freq': 'M', 'abs_filter': False}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
