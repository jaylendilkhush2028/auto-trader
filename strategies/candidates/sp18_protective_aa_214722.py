"""Backlog idea #216301 (protective_aa). Generated from research/backlog.jsonl.

protective_aa | sprint 18 (tactical_allocation) variation: n 176 -> 141; IEF -> GLD; add overlay crash_vol.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216301
    family = "protective_aa"
    description = "protective_aa | sprint 18 (tactical_allocation) variation: n 176 -> 141; IEF -> GLD; add overlay crash_vol."
    source = "Sprint 18 variation of tested idea lap_4fdaf38d9d0f_protective_aa (rule: protective_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "GLD", "SPY"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "GLD"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['GLD'], 'top_k': 4, 'protection': 2, 'n': 141}
    overlays = ['crash_vol']
