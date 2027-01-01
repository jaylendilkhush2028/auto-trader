"""Backlog idea #372997 (xs_momentum). Generated from research/backlog.jsonl.

Hold the top 3 of SPY/QQQ/IWM/DIA by 21-day return (skip 0) if positive, weekly | slight adjustment: n 21 -> 17.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372997
    family = "xs_momentum"
    description = "Hold the top 3 of SPY/QQQ/IWM/DIA by 21-day return (skip 0) if positive, weekly | slight adjustment: n 21 -> 17."
    source = "Moskowitz & Grinblatt, 'Do Industries Explain Momentum?' (J. Finance 1999); Faber (2010) https://doi.org/10.1111/0022-1082.00146"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = []
    params = {'n': 17, 'skip': 0, 'top_k': 3, 'freq': 'W', 'abs_filter': True}
    overlays = []
