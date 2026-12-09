"""Backlog idea #53430 (grid_ladder). Generated from research/backlog.jsonl.

grid_ladder | variation: step 0.02 -> 0.04; step 0.04 -> 0.032.
Why it might work: a nearby setting of a price action smc rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53430
    family = "grid_ladder"
    description = "grid_ladder | variation: step 0.02 -> 0.04; step 0.04 -> 0.032."
    source = "Sprint 2 variation of tested idea lap_fecdf3616f43_grid_ladder (rule: grid_ladder)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'n': 14, 'levels': 6, 'step': 0.032}
    overlays = []
