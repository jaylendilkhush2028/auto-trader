"""Backlog idea #60654 (wf_model). Generated from research/backlog.jsonl.

wf_model | slight adjustment: train default -> 600.
Why it might work: a nearby setting of a statistical ml rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 60654
    family = "wf_model"
    description = "wf_model | slight adjustment: train default -> 600."
    source = "Sprint 1 variation of tested idea lap_316d9ee57686_wf_model (rule: wf_model)"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'model': 'elastic_net', 'min_train': 750, 'train': 600}
    overlays = []
