"""Backlog idea #132 (xs_reversal). Generated from research/backlog.jsonl.

Buy the 2 worst performers of the past week, rebalance weekly on a 10-ETF multi-asset set.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 132
    family = "xs_reversal"
    description = "Buy the 2 worst performers of the past week, rebalance weekly on a 10-ETF multi-asset set."
    source = "Lehmann, 'Fads, Martingales, and Market Efficiency' (QJE 1990): weekly reversal https://doi.org/10.2307/2937816"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF"]
    trade_symbols = []
    params = {}
    overlays = []
