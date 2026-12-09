"""Backlog idea #39632 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_ratio_regime_22604; sp1_lead_lag_23678.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39632
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_ratio_regime_22604; sp1_lead_lag_23678."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "XLK", "TLT", "SHY", "GLD", "QLD", "XHB", "SMH"]
    trade_symbols = ["QLD", "GLD", "SMH"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'XLK', 'TLT', 'SHY', 'GLD', 'QLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'lead_lag', 'symbols': ['XHB', 'XLK', 'SHY', 'SMH', 'GLD'], 'params': {'leader': 'XHB', 'n': 202, 'risk_on': ['SMH'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}], 'risk_parity': True}
    overlays = []
