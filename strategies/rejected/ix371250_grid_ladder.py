"""Backlog idea #371250 (grid_ladder). Generated from research/backlog.jsonl.

grid_ladder | slight adjustment: + kelly exit.
Why it might work: a nearby setting of a price action smc rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371250
    family = "grid_ladder"
    description = "grid_ladder | slight adjustment: + kelly exit."
    source = "Sprint 2 variation of tested idea lap_dd3aa0f5a371_grid_ladder (rule: grid_ladder)"
    symbols = ["UPRO"]
    trade_symbols = []
    params = {'step': 0.01}
    overlays = ['vol_target', 'kelly']
