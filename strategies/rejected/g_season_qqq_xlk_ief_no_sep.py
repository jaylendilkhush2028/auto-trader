"""Backlog idea #2977 (seasonal_switch). Generated from research/backlog.jsonl.

Hold QQQ/XLK in months [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12], otherwise IEF
Why it might work: predictable cash flows (payroll, rebalancing, options hedging, central bank news) move prices on known dates.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2977
    family = "seasonal_switch"
    description = "Hold QQQ/XLK in months [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12], otherwise IEF"
    source = "Bouman & Jacobsen, 'The Halloween Indicator' (AER 2002); Jacobsen & Visaltanachoti (2009) https://doi.org/10.1257/000282802762024683"
    symbols = ["QQQ", "XLK", "IEF"]
    trade_symbols = []
    params = {'risky': ['QQQ', 'XLK'], 'safe': ['IEF'], 'months': [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12]}
    overlays = []
