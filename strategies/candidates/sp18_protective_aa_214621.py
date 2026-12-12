"""Backlog idea #216200 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: n 126 -> 158; n 158 -> 237.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216200
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: n 126 -> 158; n 158 -> 237."
    source = "Sprint 18 variation of tested idea lap_76cde3aed699_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "GLD", "SPY"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "GLD"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['GLD'], 'top_k': 4, 'protection': 0, 'n': 237}
    overlays = ['crash_vol', 'market_trend']
