"""Backlog idea #81257 (wf_model). Generated from research/backlog.jsonl.

wf_model | slight adjustment: + atr filter exit.
Why it might work: a nearby setting of a statistical ml rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 81257
    family = "wf_model"
    description = "wf_model | slight adjustment: + atr filter exit."
    source = "Sprint 1 variation of tested idea lap_9613d971ec10_wf_model (rule: wf_model)"
    symbols = ["SMH", "SPY"]
    trade_symbols = ["SMH"]
    params = {'model': 'lasso', 'min_train': 350}
    overlays = ['crash_vol', 'atr_filter']
