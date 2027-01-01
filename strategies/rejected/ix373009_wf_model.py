"""Backlog idea #373009 (wf_model). Generated from research/backlog.jsonl.

wf_model | slight adjustment: short default -> True; + market trend exit.
Why it might work: a nearby setting of a statistical ml rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 373009
    family = "wf_model"
    description = "wf_model | slight adjustment: short default -> True; + market trend exit."
    source = "Sprint 1 variation of tested idea lap_72d8477a5ab1_wf_model (rule: wf_model)"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'model': 'lda', 'thr': 0.44, 'min_train': 750, 'refit': 189, 'short': True}
    overlays = ['market_trend']
