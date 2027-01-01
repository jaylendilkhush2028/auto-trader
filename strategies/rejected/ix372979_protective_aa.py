"""Backlog idea #372979 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | slight adjustment: n 198 -> 317; + atr filter exit.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372979
    family = "protective_aa"
    description = "protective_aa | slight adjustment: n 198 -> 317; + atr filter exit."
    source = "Sprint 21 variation of tested idea lap_dc6ea8d9677d_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY"]
    trade_symbols = []
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['IEF'], 'top_k': 4, 'protection': 0, 'n': 317}
    overlays = ['vol_target', 'atr_filter']
