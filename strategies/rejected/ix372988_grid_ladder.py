"""Backlog idea #372988 (grid_ladder). Generated from research/backlog.jsonl.

grid_ladder | slight adjustment: + kelly exit.
Why it might work: a nearby setting of a price action smc rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372988
    family = "grid_ladder"
    description = "grid_ladder | slight adjustment: + kelly exit."
    source = "Sprint 2 variation of tested idea lap_3b35b7975318_grid_ladder (rule: grid_ladder)"
    symbols = ["QLD"]
    trade_symbols = []
    params = {'step': 0.03, 'levels': 4}
    overlays = ['vol_target', 'kelly']
