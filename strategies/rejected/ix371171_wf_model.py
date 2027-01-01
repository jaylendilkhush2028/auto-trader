"""Backlog idea #371171 (wf_model). Generated from research/backlog.jsonl.

wf_model | slight adjustment: thr default -> 0.44; + crash vol exit.
Why it might work: a nearby setting of a statistical ml rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371171
    family = "wf_model"
    description = "wf_model | slight adjustment: thr default -> 0.44; + crash vol exit."
    source = "Sprint 1 variation of tested idea lap_316d9ee57686_wf_model (rule: wf_model)"
    symbols = ["XLK"]
    trade_symbols = []
    params = {'model': 'elastic_net', 'refit': 101, 'thr': 0.44}
    overlays = ['crash_vol']
