"""Backlog idea #431800 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix374611_correlation_regime; ix378215_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431800
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix374611_correlation_regime; ix378215_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "SPY", "QLD"]
    trade_symbols = ["QLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SPY', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 13, 'lookback': 1361, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': ['scale_out'], 'trade_symbols': ['QLD']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.16, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': ['time_exit', 'kelly'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
