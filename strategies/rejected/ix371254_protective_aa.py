"""Backlog idea #371254 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | slight adjustment: top_k 4 -> 5.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371254
    family = "protective_aa"
    description = "protective_aa | slight adjustment: top_k 4 -> 5."
    source = "Sprint 6 variation of tested idea lap_de859c75109b_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "GLD"]
    trade_symbols = []
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['GLD'], 'top_k': 5, 'protection': 0, 'n': 189}
    overlays = []
