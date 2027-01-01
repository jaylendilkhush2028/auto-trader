"""Backlog idea #371216 (wf_model). Generated from research/backlog.jsonl.

wf_model | slight adjustment: market XLU -> XBI; model ensemble -> elastic_net.
Why it might work: a nearby setting of a statistical ml rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371216
    family = "wf_model"
    description = "wf_model | slight adjustment: market XLU -> XBI; model ensemble -> elastic_net."
    source = "Sprint 1 variation of tested idea lap_74d5404ca162_wf_model (rule: wf_model)"
    symbols = ["XBI"]
    trade_symbols = []
    params = {'model': 'elastic_net', 'thr': 0.44, 'refit': 189}
    overlays = []
