"""Backlog idea #372998 (grid_ladder). Generated from research/backlog.jsonl.

grid_ladder | slight adjustment: levels default -> 3.
Why it might work: a nearby setting of a price action smc rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372998
    family = "grid_ladder"
    description = "grid_ladder | slight adjustment: levels default -> 3."
    source = "Sprint 2 variation of tested idea lap_0a37978a4c66_grid_ladder (rule: grid_ladder)"
    symbols = ["UPRO", "SPY"]
    trade_symbols = ["UPRO"]
    params = {'n': 20, 'step': 0.025, 'levels': 3}
    overlays = ['market_trend']
