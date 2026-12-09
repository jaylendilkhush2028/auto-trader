"""Backlog idea #45827 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_markov_chain_25100; sp1_ratio_regime_22437; sp1_correlation_regime_27862.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45827
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_markov_chain_25100; sp1_ratio_regime_22437; sp1_correlation_regime_27862."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XLI", "XLU", "QQQ", "TLT", "QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB", "GLD"]
    trade_symbols = ["SMH", "QLD", "TLT", "GLD"]
    params = {'parts': [{'family': 'markov_chain', 'symbols': ['SMH'], 'params': {'thr': 0.352}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'TLT', 'QLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['QLD', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 15, 'lookback': 126, 'q': 0.85, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}], 'risk_parity': False}
    overlays = []
