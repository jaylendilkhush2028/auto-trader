"""Backlog idea #373031 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: market QQQ -> SSO; entry 0.175 -> 0.14.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 373031
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: market QQQ -> SSO; entry 0.175 -> 0.14."
    source = "Sprint 13 variation of tested idea lap_e3b60d8c6802_ibs_reversion (rule: ibs_reversion)"
    symbols = ["SSO"]
    trade_symbols = []
    params = {'entry': 0.14, 'exit': 0.8, 'max_hold': 15, 'trend': 0}
    overlays = ['vol_target']
