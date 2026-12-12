"""Backlog idea #216516 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: IEF -> GLD; protection 1 -> 2.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216516
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: IEF -> GLD; protection 1 -> 2."
    source = "Sprint 18 variation of tested idea lap_6884044331cb_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "GLD"]
    trade_symbols = []
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['GLD'], 'top_k': 4, 'protection': 2, 'n': 202}
    overlays = ['crash_vol']
