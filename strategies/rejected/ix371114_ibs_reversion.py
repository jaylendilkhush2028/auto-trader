"""Backlog idea #371114 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: market IWM -> QQQ; + atr size exit.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371114
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: market IWM -> QQQ; + atr size exit."
    source = "Sprint 13 variation of tested idea lap_a47621d0809b_ibs_reversion (rule: ibs_reversion)"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {'entry': 0.225, 'exit': 0.875, 'max_hold': 5, 'trend': 0}
    overlays = ['vol_target', 'atr_size']
