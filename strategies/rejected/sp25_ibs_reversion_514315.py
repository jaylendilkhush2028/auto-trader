"""Backlog idea #516059 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 25 (mean_reversion) variation: QQQ -> UPRO; max_hold 15 -> 22; UPRO -> QLD; entry 0.15 -> 0.105.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 516059
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 25 (mean_reversion) variation: QQQ -> UPRO; max_hold 15 -> 22; UPRO -> QLD; entry 0.15 -> 0.105."
    source = "Sprint 25 variation of tested idea lap_42d828fd49a0_ibs_reversion (rule: ibs_reversion)"
    symbols = ["QLD"]
    trade_symbols = []
    params = {'entry': 0.105, 'exit': 0.8, 'max_hold': 22, 'trend': 0}
    overlays = []
