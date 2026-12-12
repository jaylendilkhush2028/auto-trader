"""Backlog idea #216279 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: GLD -> TLT; add overlay market_trend; n 126 -> 63.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216279
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: GLD -> TLT; add overlay market_trend; n 126 -> 63."
    source = "Sprint 18 variation of tested idea lap_de859c75109b_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "GLD", "TLT", "SPY"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "GLD", "TLT"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['TLT'], 'top_k': 4, 'protection': 0, 'n': 63}
    overlays = ['market_trend']
