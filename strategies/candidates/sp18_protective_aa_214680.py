"""Backlog idea #216259 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: add overlay market_trend; protection 2 -> 3; top_k 4 -> 6.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216259
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: add overlay market_trend; protection 2 -> 3; top_k 4 -> 6."
    source = "Sprint 18 variation of tested idea lap_f116c8d77514_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SPY"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['IEF'], 'top_k': 6, 'protection': 3, 'n': 126}
    overlays = ['market_trend']
