"""Backlog idea #216179 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: top_k 4 -> 8; add overlay vol_target; drop overlay crash_vol.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216179
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: top_k 4 -> 8; add overlay vol_target; drop overlay crash_vol."
    source = "Sprint 18 variation of tested idea lap_354a1449b952_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SPY"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['IEF'], 'top_k': 8, 'protection': 2, 'n': 126}
    overlays = ['vol_target']
