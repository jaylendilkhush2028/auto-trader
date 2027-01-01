"""Backlog idea #372901 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | slight adjustment: + time exit exit.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372901
    family = "protective_aa"
    description = "protective_aa | slight adjustment: + time exit exit."
    source = "Sprint 21 variation of tested idea lap_6523ebe17eb3_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY", "SPY"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['SHY'], 'top_k': 4, 'protection': 0, 'n': 126}
    overlays = ['time_exit']
