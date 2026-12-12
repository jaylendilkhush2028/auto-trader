"""Backlog idea #216373 (canary_aa). Generated from research/backlog.jsonl.

canary_aa | sprint 18 (tactical_allocation) variation: top_k 5 -> 8; top_k 8 -> 16.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216373
    family = "canary_aa"
    description = "canary_aa | sprint 18 (tactical_allocation) variation: top_k 5 -> 8; top_k 8 -> 16."
    source = "Sprint 18 variation of tested idea lap_de4f71a4e8c1_canary_aa (rule: canary_aa)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "EEM", "AGG", "SHY", "IEF", "LQD", "SPY"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "SHY", "IEF", "LQD"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'canary': ['EEM', 'AGG'], 'safe': ['SHY', 'IEF', 'LQD'], 'top_k': 16}
    overlays = ['crash_vol']
