"""Backlog idea #86597 (wf_model). Generated from research/backlog.jsonl.

wf_model | slight adjustment: market SMH -> XLK; + breakeven exit.
Why it might work: a nearby setting of a statistical ml rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 86597
    family = "wf_model"
    description = "wf_model | slight adjustment: market SMH -> XLK; + breakeven exit."
    source = "Sprint 1 variation of tested idea lap_9613d971ec10_wf_model (rule: wf_model)"
    symbols = ["XLK"]
    trade_symbols = []
    params = {'model': 'lasso', 'refit': 189, 'min_train': 250, 'thr': 0.275}
    overlays = ['breakeven']
