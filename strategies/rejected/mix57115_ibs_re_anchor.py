"""Backlog idea #57115 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto53521_ibs_reversion; sp2_anchor_52w_37790.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57115
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto53521_ibs_reversion; sp2_anchor_52w_37790."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "QQQ", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 22, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'anchor_52w', 'symbols': ['QQQ', 'TQQQ', 'SHY'], 'params': {'anchor': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'window': 189, 'hist': 'all', 'beta': 1.0, 'mode': 'level', 'freq': 'D', 'thr': 0.94}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
