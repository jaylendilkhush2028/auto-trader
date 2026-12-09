"""Backlog idea #22205 (lead_lag). Generated from research/backlog.jsonl.

Hold XLK when high-yield credit rose over the last 40 days, else IEF With the kelly overlay (categories 463-489) | sprint 1 (pairs_stat_arb) variation: IEF -> TLT.
Why it might work: how a position is sized and exited can matter as much as the entry signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 22205
    family = "lead_lag"
    description = "Hold XLK when high-yield credit rose over the last 40 days, else IEF With the kelly overlay (categories 463-489) | sprint 1 (pairs_stat_arb) variation: IEF -> TLT."
    source = "see the rule's docstring"
    symbols = ["HYG", "XLK", "IEF", "TLT"]
    trade_symbols = ["XLK", "TLT"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['TLT'], 'invert': False}
    overlays = ['kelly']
