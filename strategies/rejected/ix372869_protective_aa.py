"""Backlog idea #372869 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | slight adjustment: n 189 -> 151.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372869
    family = "protective_aa"
    description = "protective_aa | slight adjustment: n 189 -> 151."
    source = "Sprint 6 variation of tested idea lap_6cc693e9d543_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SPY"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['IEF'], 'top_k': 5, 'protection': 2, 'n': 151}
    overlays = ['market_trend']
