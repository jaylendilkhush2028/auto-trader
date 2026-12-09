"""Backlog idea #13018 (grid_ladder). Generated from research/backlog.jsonl.

[43 Grid] Long-only grid: buy a level every `step` below the centre, sell each a step higher, capped at `levels`. On SPY (daily), settings {'step': 0.03, 'levels': 4, 'trend': 200}.
Why it might work: prices of closely related assets, or a price and its own average, are pulled back together by arbitrage capital.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 13018
    family = "grid_ladder"
    description = "[43 Grid] Long-only grid: buy a level every `step` below the centre, sell each a step higher, capped at `levels`. On SPY (daily), settings {'step': 0.03, 'levels': 4, 'trend': 200}."
    source = "Grid trading as described in Aloud, 'The Grid Trading Strategy' and exchange grid bots; bounded long-only version"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'step': 0.03, 'levels': 4, 'trend': 200}
    overlays = []
