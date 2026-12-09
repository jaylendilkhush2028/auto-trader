"""Backlog idea #81287 (wf_model). Generated from research/backlog.jsonl.

wf_model | slight adjustment: min_train default -> 400.
Why it might work: a nearby setting of a statistical ml rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 81287
    family = "wf_model"
    description = "wf_model | slight adjustment: min_train default -> 400."
    source = "Sprint 1 variation of tested idea lap_9613d971ec10_wf_model (rule: wf_model)"
    symbols = ["SMH", "SPY"]
    trade_symbols = ["SMH"]
    params = {'model': 'lasso', 'thr': 0.385, 'min_train': 400}
    overlays = ['crash_vol']
