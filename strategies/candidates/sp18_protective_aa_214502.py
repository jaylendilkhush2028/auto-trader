"""Backlog idea #216081 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: SHY -> TLT; TLT -> GLD; n 126 -> 88.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216081
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: SHY -> TLT; TLT -> GLD; n 126 -> 88."
    source = "Sprint 18 variation of tested idea lap_6523ebe17eb3_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY", "SPY", "TLT", "GLD"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "GLD"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['GLD'], 'top_k': 3, 'protection': 0, 'n': 88}
    overlays = ['crash_vol']
