"""Backlog idea #216246 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: GLD -> TLT; n 126 -> 189.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216246
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: GLD -> TLT; n 126 -> 189."
    source = "Sprint 18 variation of tested idea lap_76cde3aed699_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "GLD", "SPY", "TLT"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "TLT"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['TLT'], 'top_k': 4, 'protection': 0, 'n': 189}
    overlays = ['crash_vol', 'market_trend']
