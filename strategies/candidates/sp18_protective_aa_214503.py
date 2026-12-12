"""Backlog idea #216082 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: top_k 4 -> 3; add overlay market_trend.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216082
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: top_k 4 -> 3; add overlay market_trend."
    source = "Sprint 18 variation of tested idea lap_cd0dc89a8534_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SPY"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['IEF'], 'top_k': 3, 'protection': 2, 'n': 158}
    overlays = ['crash_vol', 'market_trend']
