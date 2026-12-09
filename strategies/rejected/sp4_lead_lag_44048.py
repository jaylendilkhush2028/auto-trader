"""Backlog idea #44882 (lead_lag). Generated from research/backlog.jsonl.

Hold QQQ when high-yield credit rose over the last 40 days, else SHY With the kelly overlay (categories 463-489) | sprint 4 (pairs_stat_arb) variation: IEF -> SHY; QQQ -> TQQQ.
Why it might work: how a position is sized and exited can matter as much as the entry signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44882
    family = "lead_lag"
    description = "Hold QQQ when high-yield credit rose over the last 40 days, else SHY With the kelly overlay (categories 463-489) | sprint 4 (pairs_stat_arb) variation: IEF -> SHY; QQQ -> TQQQ."
    source = "see the rule's docstring"
    symbols = ["HYG", "QQQ", "SHY", "IEF", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}
    overlays = ['kelly']
