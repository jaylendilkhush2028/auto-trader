"""Backlog idea #44353 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 4 (mean_reversion) variation: XLK -> SSO.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44353
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 4 (mean_reversion) variation: XLK -> SSO."
    source = "Sprint 1 variation of tested idea lap_abe4885906b9_ibs_reversion (rule: ibs_reversion)"
    symbols = ["SSO"]
    trade_symbols = []
    params = {'exit': 0.96}
    overlays = []
