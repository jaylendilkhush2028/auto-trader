"""Backlog idea #39594 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_ratio_regime_23265; sp1_lead_lag_23693.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39594
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_ratio_regime_23265; sp1_lead_lag_23693."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "SPY", "GLD", "QLD", "LQD", "QQQ", "IEF", "TQQQ"]
    trade_symbols = ["QLD", "GLD", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'GLD', 'QLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 250, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'IEF', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 101, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
