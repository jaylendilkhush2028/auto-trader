"""Backlog idea #47754 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_ibs_reversion_20155; sp1_lead_lag_22579; sp1_correlation_regime_29684; sp1_wf_model_26348.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47754
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_ibs_reversion_20155; sp1_lead_lag_22579; sp1_correlation_regime_29684; sp1_wf_model_26348."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "HYG", "SPY", "IEF", "QLD", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD", "SMH"]
    trade_symbols = ["XLK", "IEF", "QLD", "GLD", "SMH"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.18, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'SPY', 'IEF', 'QLD', 'XLK'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 30, 'lookback': 126, 'q': 0.85, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'poly_logistic', 'thr': 0.275}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
