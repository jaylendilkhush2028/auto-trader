"""Backlog idea #42128 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 3 (tactical_allocation) variation: IEF -> SHY; SHY -> GLD.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 42128
    family = "protective_aa"
    description = "protective_aa | sprint 3 (tactical_allocation) variation: IEF -> SHY; SHY -> GLD."
    source = "Sprint 3 variation of tested idea lap_95610b5acfde_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY", "GLD"]
    trade_symbols = []
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['GLD'], 'top_k': 4, 'protection': 1, 'n': 202}
    overlays = []
