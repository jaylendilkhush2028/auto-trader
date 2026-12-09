"""Backlog idea #75605 (wf_model). Generated from research/backlog.jsonl.

wf_model | slight adjustment: + scale out exit.
Why it might work: a nearby setting of a statistical ml rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 75605
    family = "wf_model"
    description = "wf_model | slight adjustment: + scale out exit."
    source = "Sprint 1 variation of tested idea lap_9613d971ec10_wf_model (rule: wf_model)"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'model': 'lasso', 'refit': 63, 'thr': 0.55}
    overlays = ['scale_out']
