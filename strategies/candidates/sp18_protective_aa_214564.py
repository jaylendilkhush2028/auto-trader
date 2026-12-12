"""Backlog idea #216143 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: add overlay market_trend; IEF -> TLT; n 158 -> 126.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216143
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: add overlay market_trend; IEF -> TLT; n 158 -> 126."
    source = "Sprint 18 variation of tested idea lap_cd0dc89a8534_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SPY", "TLT"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "TLT"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['TLT'], 'top_k': 4, 'protection': 2, 'n': 126}
    overlays = ['crash_vol', 'market_trend']
