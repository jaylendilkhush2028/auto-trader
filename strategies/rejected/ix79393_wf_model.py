"""Backlog idea #79393 (wf_model). Generated from research/backlog.jsonl.

wf_model | slight adjustment: market SMH -> QQQ; model logistic -> elastic_net.
Why it might work: a nearby setting of a statistical ml rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 79393
    family = "wf_model"
    description = "wf_model | slight adjustment: market SMH -> QQQ; model logistic -> elastic_net."
    source = "Sprint 1 variation of tested idea lap_e1bee7cf1f92_wf_model (rule: wf_model)"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {'model': 'elastic_net', 'min_train': 525}
    overlays = []
