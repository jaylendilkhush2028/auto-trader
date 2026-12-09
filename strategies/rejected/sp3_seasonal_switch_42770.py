"""Backlog idea #42770 (seasonal_switch). Generated from research/backlog.jsonl.

seasonal_switch | sprint 3 (calendar_seasonal) variation: drop overlay vol_target.
Why it might work: a nearby setting of a calendar seasonal rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 42770
    family = "seasonal_switch"
    description = "seasonal_switch | sprint 3 (calendar_seasonal) variation: drop overlay vol_target."
    source = "Sprint 3 variation of tested idea lap_b6576eba0ab7_seasonal_switch (rule: seasonal_switch)"
    symbols = ["SMH", "IEF", "GLD", "SHY"]
    trade_symbols = []
    params = {'risky': ['SMH'], 'safe': ['SHY'], 'months': [10, 11, 12, 1, 2, 3, 4, 5, 6, 7]}
    overlays = []
