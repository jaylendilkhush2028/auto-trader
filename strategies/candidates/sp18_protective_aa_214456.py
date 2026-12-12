"""Backlog idea #216035 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: n 158 -> 111; top_k 4 -> 5.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216035
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: n 158 -> 111; top_k 4 -> 5."
    source = "Sprint 18 variation of tested idea lap_122c5331e1c9_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY"]
    trade_symbols = []
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['SHY'], 'top_k': 5, 'protection': 1, 'n': 111}
    overlays = []
