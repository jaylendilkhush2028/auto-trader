"""Backlog idea #109 (xs_reversal). Generated from research/backlog.jsonl.

Buy the 2 worst performers of the past week, rebalance weekly on 18 country ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 109
    family = "xs_reversal"
    description = "Buy the 2 worst performers of the past week, rebalance weekly on 18 country ETFs."
    source = "Lehmann, 'Fads, Martingales, and Market Efficiency' (QJE 1990): weekly reversal https://doi.org/10.2307/2937816"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {}
    overlays = []
