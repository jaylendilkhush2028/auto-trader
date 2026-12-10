"""Backlog idea #174286 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: auto57390_ibs_reversion; g_lead_hyg_63_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 174286
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: auto57390_ibs_reversion; g_lead_hyg_63_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "HYG", "IEF"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.1, 'exit': 0.99, 'max_hold': 7, 'trend': 0}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
