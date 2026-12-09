"""Backlog idea #31576 (lead_lag). Generated from research/backlog.jsonl.

Hold XLK when high-yield credit rose over the last 40 days, else IEF With the breakeven overlay (categories 463-489) | slight adjustment: + atr filter exit.
Why it might work: how a position is sized and exited can matter as much as the entry signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 31576
    family = "lead_lag"
    description = "Hold XLK when high-yield credit rose over the last 40 days, else IEF With the breakeven overlay (categories 463-489) | slight adjustment: + atr filter exit."
    source = "see the rule's docstring"
    symbols = ["HYG", "XLK", "IEF", "GLD", "UPRO"]
    trade_symbols = ["UPRO", "GLD"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['UPRO'], 'risk_off': ['GLD'], 'invert': False}
    overlays = ['breakeven', 'atr_filter']
