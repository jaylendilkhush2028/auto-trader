"""Backlog idea #371161 (wf_model). Generated from research/backlog.jsonl.

wf_model | slight adjustment: market SPY -> QLD.
Why it might work: a nearby setting of a statistical ml rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371161
    family = "wf_model"
    description = "wf_model | slight adjustment: market SPY -> QLD."
    source = "Sprint 1 variation of tested idea lap_3313e0cec6db_wf_model (rule: wf_model)"
    symbols = ["QLD"]
    trade_symbols = []
    params = {'model': 'random_forest', 'thr': 0.385, 'min_train': 625}
    overlays = []
