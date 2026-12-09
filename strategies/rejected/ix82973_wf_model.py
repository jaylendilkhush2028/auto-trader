"""Backlog idea #82973 (wf_model). Generated from research/backlog.jsonl.

wf_model | slight adjustment: thr default -> 0.33; + atr size exit.
Why it might work: a nearby setting of a statistical ml rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 82973
    family = "wf_model"
    description = "wf_model | slight adjustment: thr default -> 0.33; + atr size exit."
    source = "Sprint 1 variation of tested idea lap_40aba6f1c34e_wf_model (rule: wf_model)"
    symbols = ["XLK", "SPY"]
    trade_symbols = ["XLK"]
    params = {'model': 'lasso', 'thr': 0.33}
    overlays = ['market_trend', 'atr_size']
