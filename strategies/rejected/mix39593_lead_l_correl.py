"""Backlog idea #39593 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_lead_lag_23512; sp1_correlation_regime_28900.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39593
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_lead_lag_23512; sp1_correlation_regime_28900."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "XLK", "SHY", "SSO", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD"]
    trade_symbols = ["SSO", "SHY", "QLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'SHY', 'SSO'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['SSO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'SHY', 'n': 10, 'lookback': 126, 'q': 0.85, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': True}
    overlays = []
