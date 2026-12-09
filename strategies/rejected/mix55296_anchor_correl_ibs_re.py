"""Backlog idea #55296 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp2_anchor_52w_38285; sp2_correlation_regime_34436; sp1_ibs_reversion_19308.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55296
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp2_anchor_52w_38285; sp2_correlation_regime_34436; sp1_ibs_reversion_19308."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DIA", "QLD", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "GLD", "TQQQ"]
    trade_symbols = ["QLD", "TLT", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'anchor_52w', 'symbols': ['DIA', 'QLD', 'TLT'], 'params': {'anchor': 'DIA', 'risk_on': 'QLD', 'risk_off': 'TLT', 'window': 126, 'hist': 'all', 'beta': 0.75, 'mode': 'level', 'freq': 'D', 'thr': 0.92}, 'overlays': [], 'trade_symbols': ['QLD', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'QLD', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 13, 'lookback': 63, 'q': 0.9, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.438, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
