"""Backlog idea #123770 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto53521_ibs_reversion; sp1_lead_lag_23693.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 123770
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto53521_ibs_reversion; sp1_lead_lag_23693."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "LQD", "QQQ", "IEF"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 22, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'IEF', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 101, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
