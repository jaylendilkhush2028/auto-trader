"""Backlog idea #16581 (lead_lag). Generated from research/backlog.jsonl.

Hold XLK when high-yield credit rose over the last 40 days, else IEF With the breakeven overlay (categories 463-489).
Why it might work: how a position is sized and exited can matter as much as the entry signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 16581
    family = "lead_lag"
    description = "Hold XLK when high-yield credit rose over the last 40 days, else IEF With the breakeven overlay (categories 463-489)."
    source = "see the rule's docstring"
    symbols = ["HYG", "XLK", "IEF"]
    trade_symbols = ["XLK", "IEF"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['breakeven']
