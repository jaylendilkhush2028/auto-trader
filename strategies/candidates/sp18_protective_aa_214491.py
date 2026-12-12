"""Backlog idea #216070 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: top_k 4 -> 2; add overlay market_trend; n 126 -> 252.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216070
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: top_k 4 -> 2; add overlay market_trend; n 126 -> 252."
    source = "Sprint 18 variation of tested idea lap_de859c75109b_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "GLD", "SPY"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "GLD"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['GLD'], 'top_k': 2, 'protection': 0, 'n': 252}
    overlays = ['market_trend']
