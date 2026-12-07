"""Backlog idea #782 (xs_momentum). Generated from research/backlog.jsonl.

Hold the top 2 by 6-month return if positive, monthly on 6 commodity ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 782
    family = "xs_momentum"
    description = "Hold the top 2 by 6-month return if positive, monthly on 6 commodity ETFs."
    source = "Moskowitz & Grinblatt, 'Do Industries Explain Momentum?' (J. Finance 1999); Faber (2010) https://doi.org/10.1111/0022-1082.00146"
    symbols = ["GLD", "SLV", "DBC", "USO", "DBA", "GDX"]
    trade_symbols = []
    params = {'n': 126, 'skip': 0, 'abs_filter': True, 'top_k': 2}
    overlays = []
