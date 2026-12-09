"""Backlog idea #16578 (lead_lag). Generated from research/backlog.jsonl.

Hold SPY when high-yield credit rose over the last 40 days, else IEF With the atr filter overlay (categories 463-489).
Why it might work: how a position is sized and exited can matter as much as the entry signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 16578
    family = "lead_lag"
    description = "Hold SPY when high-yield credit rose over the last 40 days, else IEF With the atr filter overlay (categories 463-489)."
    source = "see the rule's docstring"
    symbols = ["HYG", "SPY", "IEF"]
    trade_symbols = ["SPY", "IEF"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['atr_filter']
