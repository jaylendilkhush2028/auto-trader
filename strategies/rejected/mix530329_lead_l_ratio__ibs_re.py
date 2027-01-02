"""Backlog idea #530329 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_lead_lqd_20_tqqq_ief; sp25_ratio_regime_514690; sp25_ibs_reversion_513801.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 530329
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_lead_lqd_20_tqqq_ief; sp25_ratio_regime_514690; sp25_ibs_reversion_513801."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "IEF", "XLI", "XLU", "QQQ", "SPY", "XLK"]
    trade_symbols = ["TQQQ", "IEF", "XLK"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'SPY', 'XLK'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 120, 'risk_on': ['XLK'], 'risk_off': ['IEF']}, 'overlays': ['kelly'], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.876, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
