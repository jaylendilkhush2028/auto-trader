"""Backlog idea #16563 (lead_lag). Generated from research/backlog.jsonl.

Hold QQQ when high-yield credit rose over the last 40 days, else IEF With the chandelier overlay (categories 463-489).
Why it might work: how a position is sized and exited can matter as much as the entry signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 16563
    family = "lead_lag"
    description = "Hold QQQ when high-yield credit rose over the last 40 days, else IEF With the chandelier overlay (categories 463-489)."
    source = "see the rule's docstring"
    symbols = ["HYG", "QQQ", "IEF"]
    trade_symbols = ["QQQ", "IEF"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['chandelier']
