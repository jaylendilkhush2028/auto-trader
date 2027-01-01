"""Backlog idea #371220 (wf_model). Generated from research/backlog.jsonl.

wf_model | slight adjustment: market XLK -> SMH; thr default -> 0.44; + time exit exit.
Why it might work: a nearby setting of a statistical ml rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371220
    family = "wf_model"
    description = "wf_model | slight adjustment: market XLK -> SMH; thr default -> 0.44; + time exit exit."
    source = "Sprint 1 variation of tested idea lap_cd34e400a333_wf_model (rule: wf_model)"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'model': 'linreg', 'refit': 88, 'thr': 0.44}
    overlays = ['vol_target', 'time_exit']
