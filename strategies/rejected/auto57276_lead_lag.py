"""Backlog idea #57276 (lead_lag). Generated from research/backlog.jsonl.

Hold XLK when high-yield credit rose over the last 40 days, else IEF With the breakeven overlay (categories 463-489) | variation: SHY -> IEF; n 40 -> 32; n 32 -> 40.
Why it might work: how a position is sized and exited can matter as much as the entry signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57276
    family = "lead_lag"
    description = "Hold XLK when high-yield credit rose over the last 40 days, else IEF With the breakeven overlay (categories 463-489) | variation: SHY -> IEF; n 40 -> 32; n 32 -> 40."
    source = "see the rule's docstring"
    symbols = ["HYG", "XLK", "IEF", "TLT", "SHY", "TQQQ"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['breakeven']
