"""Backlog idea #371259 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | slight adjustment: top_k 4 -> 6.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371259
    family = "protective_aa"
    description = "protective_aa | slight adjustment: top_k 4 -> 6."
    source = "Sprint 6 variation of tested idea lap_dc6ea8d9677d_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY", "SPY"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['IEF'], 'top_k': 6, 'protection': 0, 'n': 126}
    overlays = ['market_trend']
