"""Backlog idea #526717 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp25_ibs_reversion_513803; g_lead_lqd_63_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 526717
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp25_ibs_reversion_513803; g_lead_lqd_63_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["UPRO", "LQD", "QLD", "IEF"]
    trade_symbols = ["UPRO", "QLD", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.16, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': ['breakeven'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = []
