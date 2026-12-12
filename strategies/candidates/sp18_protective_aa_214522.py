"""Backlog idea #216101 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: n 126 -> 252; GLD -> TLT.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216101
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: n 126 -> 252; GLD -> TLT."
    source = "Sprint 18 variation of tested idea lap_60232653a72f_protective_aa (rule: protective_aa)"
    symbols = ["SPY", "QQQ", "IWM", "IEF", "GLD", "TLT"]
    trade_symbols = []
    params = {'risky': ['SPY', 'QQQ', 'IWM'], 'safe': ['TLT'], 'top_k': 2, 'protection': 1, 'n': 252}
    overlays = []
