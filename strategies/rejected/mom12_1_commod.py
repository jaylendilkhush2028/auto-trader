"""Backlog idea #755 (xs_momentum). Generated from research/backlog.jsonl.

Hold the top 2 by 12-month return skipping the last month, monthly on 6 commodity ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 755
    family = "xs_momentum"
    description = "Hold the top 2 by 12-month return skipping the last month, monthly on 6 commodity ETFs."
    source = "Moskowitz & Grinblatt, 'Do Industries Explain Momentum?' (J. Finance 1999); Faber (2010) https://doi.org/10.1111/0022-1082.00146"
    symbols = ["GLD", "SLV", "DBC", "USO", "DBA", "GDX"]
    trade_symbols = []
    params = {'top_k': 2}
    overlays = []
