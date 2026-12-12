"""Backlog idea #216176 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: add overlay crash_vol; IEF -> GLD; top_k 4 -> 3.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216176
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: add overlay crash_vol; IEF -> GLD; top_k 4 -> 3."
    source = "Sprint 18 variation of tested idea lap_6cc693e9d543_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SPY", "GLD"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "GLD"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['GLD'], 'top_k': 3, 'protection': 2, 'n': 189}
    overlays = ['crash_vol']
