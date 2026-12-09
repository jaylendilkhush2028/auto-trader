"""Backlog idea #43590 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_cross_qld_100_200; sp1_correlation_regime_29174; sp1_ibs_reversion_20362.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43590
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_cross_qld_100_200; sp1_correlation_regime_29174; sp1_ibs_reversion_20362."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "TLT"]
    trade_symbols = ["QLD", "UPRO", "TLT", "XLK"]
    params = {'parts': [{'family': 'sma_cross', 'symbols': ['QLD'], 'params': {'fast': 100, 'slow': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'TLT', 'n': 21, 'lookback': 126, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.2, 'exit': 0.876, 'max_hold': 20, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
