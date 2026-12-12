"""Backlog idea #216425 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: n 158 -> 79; SHY -> GLD; add overlay crash_vol.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216425
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: n 158 -> 79; SHY -> GLD; add overlay crash_vol."
    source = "Sprint 18 variation of tested idea lap_dc6ea8d9677d_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY", "GLD", "SPY"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY", "GLD"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['GLD'], 'top_k': 4, 'protection': 0, 'n': 79}
    overlays = ['crash_vol']
