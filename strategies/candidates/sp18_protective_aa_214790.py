"""Backlog idea #216369 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: n 158 -> 111; top_k 4 -> 5.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216369
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: n 158 -> 111; top_k 4 -> 5."
    source = "Sprint 18 variation of tested idea lap_dc6ea8d9677d_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY"]
    trade_symbols = []
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['SHY'], 'top_k': 5, 'protection': 0, 'n': 111}
    overlays = []
