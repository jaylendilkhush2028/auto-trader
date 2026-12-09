"""Backlog idea #39575 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_ibs_smh_0p3_0p8_3_0; sp1_correlation_regime_27862.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39575
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_ibs_smh_0p3_0p8_3_0; sp1_correlation_regime_27862."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD"]
    trade_symbols = ["SMH", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.3, 'exit': 0.8, 'max_hold': 3, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 15, 'lookback': 126, 'q': 0.85, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}], 'risk_parity': True}
    overlays = []
