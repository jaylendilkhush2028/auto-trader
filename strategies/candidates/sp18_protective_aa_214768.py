"""Backlog idea #216347 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: protection 2 -> 4; drop overlay crash_vol; IEF -> GLD.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216347
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: protection 2 -> 4; drop overlay crash_vol; IEF -> GLD."
    source = "Sprint 18 variation of tested idea lap_cd0dc89a8534_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "GLD"]
    trade_symbols = []
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['GLD'], 'top_k': 4, 'protection': 4, 'n': 158}
    overlays = []
