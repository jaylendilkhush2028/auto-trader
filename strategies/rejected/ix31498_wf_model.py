"""Backlog idea #31498 (wf_model). Generated from research/backlog.jsonl.

wf_model | common idea: market QQQ -> SMH.
Why it might work: a nearby setting of a statistical ml rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 31498
    family = "wf_model"
    description = "wf_model | common idea: market QQQ -> SMH."
    source = "Sprint 1 variation of tested idea lap_7355cb8f28c2_wf_model (rule: wf_model)"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'model': 'poly_logistic', 'refit': 101, 'thr': 0.275}
    overlays = []
