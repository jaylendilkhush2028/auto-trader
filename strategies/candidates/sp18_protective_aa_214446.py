"""Backlog idea #216025 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: GLD -> IEF; top_k 4 -> 2; add overlay vol_target.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216025
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: GLD -> IEF; top_k 4 -> 2; add overlay vol_target."
    source = "Sprint 18 variation of tested idea lap_76cde3aed699_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "GLD", "SPY"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['IEF'], 'top_k': 2, 'protection': 0, 'n': 126}
    overlays = ['crash_vol', 'market_trend', 'vol_target']
