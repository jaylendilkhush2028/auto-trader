"""Backlog idea #372849 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: + atr size exit.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372849
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: + atr size exit."
    source = "Sprint 1 variation of tested idea lap_73d5b0271432_ibs_reversion (rule: ibs_reversion)"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {'entry': 0.126, 'exit': 0.7, 'max_hold': 10, 'trend': 0}
    overlays = ['atr_size']
