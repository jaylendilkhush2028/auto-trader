"""Backlog idea #77590 (wf_model). Generated from research/backlog.jsonl.

wf_model | common idea: market SPY -> SMH.
Why it might work: a nearby setting of a statistical ml rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 77590
    family = "wf_model"
    description = "wf_model | common idea: market SPY -> SMH."
    source = "Sprint 1 variation of tested idea lap_3313e0cec6db_wf_model (rule: wf_model)"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'model': 'random_forest', 'thr': 0.385, 'min_train': 625}
    overlays = []
