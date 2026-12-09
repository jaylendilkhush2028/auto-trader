"""Backlog idea #47818 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_correlation_regime_29474; sp1_lead_lag_22370; sp1_ibs_reversion_20878.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47818
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_correlation_regime_29474; sp1_lead_lag_22370; sp1_ibs_reversion_20878."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH", "TLT", "HYG", "QQQ", "IEF", "SSO", "UPRO"]
    trade_symbols = ["SMH", "TLT", "SSO", "IEF", "UPRO"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'TLT', 'n': 15, 'lookback': 126, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'TLT']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SSO'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.2, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
