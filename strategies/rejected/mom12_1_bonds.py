"""Backlog idea #730 (xs_momentum). Generated from research/backlog.jsonl.

Hold the top 3 by 12-month return skipping the last month, monthly on 8 bond ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 730
    family = "xs_momentum"
    description = "Hold the top 3 by 12-month return skipping the last month, monthly on 8 bond ETFs."
    source = "Moskowitz & Grinblatt, 'Do Industries Explain Momentum?' (J. Finance 1999); Faber (2010) https://doi.org/10.1111/0022-1082.00146"
    symbols = ["TLT", "IEF", "SHY", "LQD", "HYG", "TIP", "AGG", "EMB"]
    trade_symbols = []
    params = {}
    overlays = []
