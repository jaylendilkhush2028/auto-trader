"""Backlog idea #216237 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: IEF -> GLD; GLD -> SHY; top_k 4 -> 3.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216237
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: IEF -> GLD; GLD -> SHY; top_k 4 -> 3."
    source = "Sprint 18 variation of tested idea lap_354a1449b952_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SPY", "GLD", "SHY"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "SHY"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['SHY'], 'top_k': 3, 'protection': 2, 'n': 126}
    overlays = ['crash_vol']
