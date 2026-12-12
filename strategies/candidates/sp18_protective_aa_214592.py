"""Backlog idea #216171 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: add overlay crash_vol; add overlay vol_target.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216171
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: add overlay crash_vol; add overlay vol_target."
    source = "Sprint 18 variation of tested idea lap_dc6ea8d9677d_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY", "SPY"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['SHY'], 'top_k': 4, 'protection': 0, 'n': 158}
    overlays = ['crash_vol', 'vol_target']
