"""Backlog idea #216346 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: n 126 -> 158; top_k 4 -> 6.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216346
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: n 126 -> 158; top_k 4 -> 6."
    source = "Sprint 18 variation of tested idea lap_de859c75109b_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "GLD"]
    trade_symbols = []
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['GLD'], 'top_k': 6, 'protection': 0, 'n': 158}
    overlays = []
