"""Backlog idea #415 (xs_reversal). Generated from research/backlog.jsonl.

Buy the 2 worst performers of the past week, rebalance weekly on US style ETFs (value/growth/size).
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 415
    family = "xs_reversal"
    description = "Buy the 2 worst performers of the past week, rebalance weekly on US style ETFs (value/growth/size)."
    source = "Lehmann, 'Fads, Martingales, and Market Efficiency' (QJE 1990): weekly reversal https://doi.org/10.2307/2937816"
    symbols = ["IWD", "IWF", "IWN", "IWO", "MDY", "SPY"]
    trade_symbols = []
    params = {}
    overlays = []
