"""Backlog idea #216190 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: SHY -> GLD; GLD -> TLT; top_k 4 -> 3.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216190
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: SHY -> GLD; GLD -> TLT; top_k 4 -> 3."
    source = "Sprint 18 variation of tested idea lap_122c5331e1c9_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY", "GLD", "TLT"]
    trade_symbols = []
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['TLT'], 'top_k': 3, 'protection': 1, 'n': 158}
    overlays = []
