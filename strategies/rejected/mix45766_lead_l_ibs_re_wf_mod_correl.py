"""Backlog idea #45766 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_23678; sp1_ibs_reversion_20580; sp1_wf_model_26639; sp1_correlation_regime_29334.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45766
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_23678; sp1_ibs_reversion_20580; sp1_wf_model_26639; sp1_correlation_regime_29334."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XHB", "XLK", "SHY", "SMH", "GLD", "UPRO", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD"]
    trade_symbols = ["SMH", "GLD", "UPRO", "XLK", "QLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XHB', 'XLK', 'SHY', 'SMH', 'GLD'], 'params': {'leader': 'XHB', 'n': 202, 'risk_on': ['SMH'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.2, 'exit': 0.7, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'wf_model', 'symbols': ['XLK'], 'params': {'model': 'lda', 'thr': 0.44, 'refit': 63}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 15, 'lookback': 252, 'q': 0.9, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': False}
    overlays = []
