"""Backlog idea #372885 (grid_ladder). Generated from research/backlog.jsonl.

grid_ladder | slight adjustment: step 0.015 -> 0.009.
Why it might work: a nearby setting of a price action smc rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372885
    family = "grid_ladder"
    description = "grid_ladder | slight adjustment: step 0.015 -> 0.009."
    source = "Sprint 2 variation of tested idea lap_e74c172e726d_grid_ladder (rule: grid_ladder)"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'step': 0.009}
    overlays = ['vol_target']
