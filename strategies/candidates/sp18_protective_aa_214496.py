"""Backlog idea #216075 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: add overlay crash_vol; add overlay vol_target.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216075
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: add overlay crash_vol; add overlay vol_target."
    source = "Sprint 18 variation of tested idea lap_9bafecb3c7a1_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SPY"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['IEF'], 'top_k': 4, 'protection': 1, 'n': 176}
    overlays = ['crash_vol', 'vol_target']
