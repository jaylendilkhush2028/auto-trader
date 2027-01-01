"""Backlog idea #374664 (grid_ladder). Generated from research/backlog.jsonl.

grid_ladder | slight adjustment: levels 9 -> 11; + kelly exit.
Why it might work: a nearby setting of a price action smc rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374664
    family = "grid_ladder"
    description = "grid_ladder | slight adjustment: levels 9 -> 11; + kelly exit."
    source = "Sprint 2 variation of tested idea lap_5a56483ebca3_grid_ladder (rule: grid_ladder)"
    symbols = ["TQQQ", "SPY"]
    trade_symbols = ["TQQQ"]
    params = {'n': 40, 'step': 0.015, 'levels': 11}
    overlays = ['crash_vol', 'kelly']
