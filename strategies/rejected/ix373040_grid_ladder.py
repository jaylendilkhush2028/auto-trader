"""Backlog idea #373040 (grid_ladder). Generated from research/backlog.jsonl.

grid_ladder | slight adjustment: levels 4 -> 5; + breakeven exit.
Why it might work: a nearby setting of a price action smc rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 373040
    family = "grid_ladder"
    description = "grid_ladder | slight adjustment: levels 4 -> 5; + breakeven exit."
    source = "Sprint 2 variation of tested idea lap_136eb7b0efa4_grid_ladder (rule: grid_ladder)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "SPY"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM"]
    params = {'levels': 5, 'step': 0.04}
    overlays = ['market_trend', 'vol_target', 'breakeven']
