"""Backlog idea #371234 (lead_lag). Generated from research/backlog.jsonl.

Hold XLK when high-yield credit rose over the last 40 days, else IEF With the kelly overlay (categories 463-489) | slight adjustment: n 28 -> 45.
Why it might work: how a position is sized and exited can matter as much as the entry signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371234
    family = "lead_lag"
    description = "Hold XLK when high-yield credit rose over the last 40 days, else IEF With the kelly overlay (categories 463-489) | slight adjustment: n 28 -> 45."
    source = "see the rule's docstring"
    symbols = ["HYG", "XLK", "IEF", "SPY", "TLT"]
    trade_symbols = ["XLK", "TLT"]
    params = {'leader': 'HYG', 'n': 45, 'risk_on': ['XLK'], 'risk_off': ['TLT'], 'invert': False}
    overlays = ['kelly', 'crash_vol']
