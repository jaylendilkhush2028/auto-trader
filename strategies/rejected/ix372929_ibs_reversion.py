"""Backlog idea #372929 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: entry 0.1 -> 0.06; + vol target exit.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372929
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: entry 0.1 -> 0.06; + vol target exit."
    source = "Sprint 10 variation of tested idea lap_3af9c02fe30b_ibs_reversion (rule: ibs_reversion)"
    symbols = ["UPRO"]
    trade_symbols = []
    params = {'entry': 0.06, 'exit': 0.8, 'max_hold': 16, 'trend': 0}
    overlays = ['time_exit', 'vol_target']
