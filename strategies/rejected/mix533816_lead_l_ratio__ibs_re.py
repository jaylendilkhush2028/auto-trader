"""Backlog idea #533816 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_lead_hyg_20_tqqq_ief; sp25_ratio_regime_514668; sp25_ibs_reversion_513566.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 533816
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_lead_hyg_20_tqqq_ief; sp25_ratio_regime_514668; sp25_ibs_reversion_513566."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "TQQQ", "IEF", "XLI", "XLU", "XLK", "GLD", "SHY", "SPY"]
    trade_symbols = ["TQQQ", "IEF", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'XLK', 'GLD', 'SHY', 'SPY', 'TQQQ'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.131, 'exit': 0.99, 'max_hold': 4, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
