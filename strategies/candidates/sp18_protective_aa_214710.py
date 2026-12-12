"""Backlog idea #216289 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: top_k 2 -> 3; add overlay crash_vol; add overlay market_trend.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216289
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: top_k 2 -> 3; add overlay crash_vol; add overlay market_trend."
    source = "Sprint 18 variation of tested idea lap_60232653a72f_protective_aa (rule: protective_aa)"
    symbols = ["SPY", "QQQ", "IWM", "IEF", "GLD"]
    trade_symbols = []
    params = {'risky': ['SPY', 'QQQ', 'IWM'], 'safe': ['GLD'], 'top_k': 3, 'protection': 1, 'n': 126}
    overlays = ['crash_vol', 'market_trend']
