"""Backlog idea #86571 (wf_model). Generated from research/backlog.jsonl.

wf_model | slight adjustment: market QQQ -> DIA; min_train 625 -> 500.
Why it might work: a nearby setting of a statistical ml rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 86571
    family = "wf_model"
    description = "wf_model | slight adjustment: market QQQ -> DIA; min_train 625 -> 500."
    source = "Sprint 1 variation of tested idea lap_9613d971ec10_wf_model (rule: wf_model)"
    symbols = ["DIA"]
    trade_symbols = []
    params = {'model': 'lasso', 'min_train': 500}
    overlays = ['vol_target']
