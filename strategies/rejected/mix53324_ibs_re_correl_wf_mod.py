"""Backlog idea #53324 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_20153; sp5_correlation_regime_50352; sp1_wf_model_25852.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53324
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_20153; sp5_correlation_regime_50352; sp1_wf_model_25852."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "SPY", "SMH"]
    trade_symbols = ["QLD", "XLY", "IEF", "SMH"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLY', 'risk_off': 'IEF', 'n': 15, 'lookback': 403, 'q': 0.85, 'trend': 52, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['XLY', 'IEF']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'random_forest', 'thr': 0.275}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
