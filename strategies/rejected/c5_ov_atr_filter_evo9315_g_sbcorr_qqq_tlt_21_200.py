"""Backlog idea #16594 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

60/40 QQQ/TLT while their 21-day correlation is negative; otherwise half in each only if above its 200-day | mutation: n 21 -> 10. With the atr filter overlay (categories 463-489).
Why it might work: how a position is sized and exited can matter as much as the entry signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 16594
    family = "stock_bond_corr_regime"
    description = "60/40 QQQ/TLT while their 21-day correlation is negative; otherwise half in each only if above its 200-day | mutation: n 21 -> 10. With the atr filter overlay (categories 463-489)."
    source = "see the rule's docstring"
    symbols = ["QQQ", "TLT"]
    trade_symbols = []
    params = {'eq': 'QQQ', 'bond': 'TLT', 'n': 10, 'trend': 200}
    overlays = ['atr_filter']
