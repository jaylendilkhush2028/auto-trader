"""Backlog idea #216182 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: n 126 -> 88; n 88 -> 44; IEF -> TLT.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216182
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: n 126 -> 88; n 88 -> 44; IEF -> TLT."
    source = "Sprint 18 variation of tested idea lap_f116c8d77514_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SPY", "TLT"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "TLT"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['TLT'], 'top_k': 4, 'protection': 2, 'n': 44}
    overlays = []
