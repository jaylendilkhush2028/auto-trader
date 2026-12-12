"""Backlog idea #216162 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: add overlay vol_target; n 158 -> 198.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216162
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: add overlay vol_target; n 158 -> 198."
    source = "Sprint 18 variation of tested idea lap_122c5331e1c9_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY"]
    trade_symbols = []
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['SHY'], 'top_k': 4, 'protection': 1, 'n': 198}
    overlays = ['vol_target']
