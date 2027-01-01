"""Backlog idea #431810 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix376432_ibs_reversion; g_lead_hyg_20_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431810
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix376432_ibs_reversion; g_lead_hyg_20_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "HYG", "QLD", "IEF"]
    trade_symbols = ["SMH", "QLD", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.21, 'exit': 0.25, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QLD', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = []
