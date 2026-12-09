"""Backlog idea #16722 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

60/40 QQQ/IEF while their 21-day correlation is negative; otherwise half in each only if above its 200-day | mutation: trend 200 -> 300 | mutation: n 21 -> 10 | mutation: n 10 -> 5. With the atr filter overlay (categories 463-489).
Why it might work: how a position is sized and exited can matter as much as the entry signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 16722
    family = "stock_bond_corr_regime"
    description = "60/40 QQQ/IEF while their 21-day correlation is negative; otherwise half in each only if above its 200-day | mutation: trend 200 -> 300 | mutation: n 21 -> 10 | mutation: n 10 -> 5. With the atr filter overlay (categories 463-489)."
    source = "see the rule's docstring"
    symbols = ["QQQ", "IEF"]
    trade_symbols = []
    params = {'eq': 'QQQ', 'bond': 'IEF', 'n': 5, 'trend': 300}
    overlays = ['atr_filter']
