"""Backlog idea #39626 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: evo13437_g_ratio_xli_xlu_50_tqqq_ief; sp1_ibs_reversion_20757; sp1_lead_lag_22579.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39626
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: evo13437_g_ratio_xli_xlu_50_tqqq_ief; sp1_ibs_reversion_20757; sp1_lead_lag_22579."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "TQQQ", "IEF", "SPY", "SSO", "HYG", "QLD", "XLK"]
    trade_symbols = ["TQQQ", "IEF", "SSO", "XLK"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'TQQQ', 'IEF', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SSO'], 'params': {'entry': 0.2, 'exit': 0.84, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'SPY', 'IEF', 'QLD', 'XLK'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['XLK', 'IEF']}], 'risk_parity': True}
    overlays = []
