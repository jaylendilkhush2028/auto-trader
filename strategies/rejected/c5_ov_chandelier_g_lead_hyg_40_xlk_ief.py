"""Backlog idea #16579 (lead_lag). Generated from research/backlog.jsonl.

Hold XLK when high-yield credit rose over the last 40 days, else IEF With the chandelier overlay (categories 463-489).
Why it might work: how a position is sized and exited can matter as much as the entry signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 16579
    family = "lead_lag"
    description = "Hold XLK when high-yield credit rose over the last 40 days, else IEF With the chandelier overlay (categories 463-489)."
    source = "see the rule's docstring"
    symbols = ["HYG", "XLK", "IEF"]
    trade_symbols = ["XLK", "IEF"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['chandelier']
