"""Backlog idea #80153 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix79413_ibs_reversion; sp1_lead_lag_22497.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 80153
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix79413_ibs_reversion; sp1_lead_lag_22497."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "LQD", "QQQ", "TLT", "SHY", "TQQQ"]
    trade_symbols = ["QLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.225, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['breakeven'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 88, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
