"""Backlog idea #216505 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: IEF -> SHY; SHY -> IEF; n 202 -> 252.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216505
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: IEF -> SHY; SHY -> IEF; n 202 -> 252."
    source = "Sprint 18 variation of tested idea lap_6884044331cb_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY"]
    trade_symbols = []
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['IEF'], 'top_k': 4, 'protection': 1, 'n': 252}
    overlays = ['crash_vol']
