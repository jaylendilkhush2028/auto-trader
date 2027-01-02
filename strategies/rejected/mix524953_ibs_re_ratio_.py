"""Backlog idea #524953 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp25_ibs_reversion_513100; g_ratio_xhb_spy_200_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 524953
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp25_ibs_reversion_513100; g_ratio_xhb_spy_200_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XHB", "SPY", "IEF"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'TQQQ', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
