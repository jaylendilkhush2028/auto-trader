"""Backlog idea #216489 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: protection 1 -> 2; top_k 4 -> 8; IEF -> TLT.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216489
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: protection 1 -> 2; top_k 4 -> 8; IEF -> TLT."
    source = "Sprint 18 variation of tested idea lap_95610b5acfde_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "TLT"]
    trade_symbols = []
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['TLT'], 'top_k': 8, 'protection': 2, 'n': 202}
    overlays = []
