"""Backlog idea #22158 (lead_lag). Generated from research/backlog.jsonl.

Hold QQQ when high-yield credit rose over the last 40 days, else IEF With the kelly overlay (categories 463-489) | sprint 1 (pairs_stat_arb) variation: IEF -> SHY.
Why it might work: how a position is sized and exited can matter as much as the entry signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 22158
    family = "lead_lag"
    description = "Hold QQQ when high-yield credit rose over the last 40 days, else IEF With the kelly overlay (categories 463-489) | sprint 1 (pairs_stat_arb) variation: IEF -> SHY."
    source = "see the rule's docstring"
    symbols = ["HYG", "QQQ", "IEF", "SHY"]
    trade_symbols = ["QQQ", "SHY"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}
    overlays = ['kelly']
