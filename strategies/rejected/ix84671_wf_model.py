"""Backlog idea #84671 (wf_model). Generated from research/backlog.jsonl.

wf_model | slight adjustment: market TQQQ -> XLY.
Why it might work: a nearby setting of a statistical ml rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 84671
    family = "wf_model"
    description = "wf_model | slight adjustment: market TQQQ -> XLY."
    source = "Sprint 1 variation of tested idea lap_9613d971ec10_wf_model (rule: wf_model)"
    symbols = ["XLY"]
    trade_symbols = []
    params = {'model': 'lasso', 'train': 1250}
    overlays = []
