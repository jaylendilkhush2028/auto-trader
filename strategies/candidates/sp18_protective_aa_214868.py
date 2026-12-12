"""Backlog idea #216447 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: protection 1 -> 2; top_k 4 -> 8; add overlay market_trend.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216447
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: protection 1 -> 2; top_k 4 -> 8; add overlay market_trend."
    source = "Sprint 18 variation of tested idea lap_122c5331e1c9_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY", "SPY"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['SHY'], 'top_k': 8, 'protection': 2, 'n': 158}
    overlays = ['market_trend']
