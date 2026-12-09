"""Backlog idea #30097 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_18983; sp1_correlation_regime_27674; sp1_wf_model_26274.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30097
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_18983; sp1_correlation_regime_27674; sp1_wf_model_26274."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "GLD", "SMH"]
    trade_symbols = ["QLD", "SPY", "GLD", "SMH"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.2, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'GLD', 'n': 30, 'lookback': 504, 'q': 0.8, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SPY', 'GLD']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'lda', 'thr': 0.352}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
