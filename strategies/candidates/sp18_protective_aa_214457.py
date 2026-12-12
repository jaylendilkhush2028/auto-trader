"""Backlog idea #216036 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: IEF -> TLT; TLT -> SHY.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216036
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: IEF -> TLT; TLT -> SHY."
    source = "Sprint 18 variation of tested idea lap_6cc693e9d543_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "TLT", "SHY"]
    trade_symbols = []
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['SHY'], 'top_k': 4, 'protection': 2, 'n': 189}
    overlays = []
