"""Backlog idea #47799 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_21168; sp1_wf_model_25680; sp1_correlation_regime_28233.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47799
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_21168; sp1_wf_model_25680; sp1_correlation_regime_28233."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SMH", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF"]
    trade_symbols = ["TQQQ", "SMH", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'linreg', 'refit': 252}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 10, 'lookback': 756, 'q': 0.75, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
